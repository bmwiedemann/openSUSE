#
# spec file for package minizip-ng
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


%define build_flavor @BUILD_FLAVOR@%{nil}
%define pkg_name minizip-ng

# TODO
%if "%{build_flavor}" == "compat"
Name:           minizip
%global         soname libminizip1
%global         compat_mode ON
%else
Name:           minizip-ng
%global         soname libminizip-ng4
%global         compat_mode OFF
%endif

Version:        4.1.0
Release:        0
Summary:        Companion library to zlib-ng for reading and writing ZIP files
License:        Zlib
URL:            https://github.com/zlib-ng/minizip-ng
Source:         https://github.com/zlib-ng/minizip-ng/archive/refs/tags/%version.tar.gz
Source1:        minizip-ng-tests.run
Source2:        minizip-ng-rpmlintrc
BuildRequires:  cmake >= 3.11.0
BuildRequires:  gcc-c++
BuildRequires:  gtest
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(zlib-ng)

%description
%{name} is a ZIP file manipulation library.

It has support for:
* Basic read-write operation on zip archives (adding files and removing
  files) on a high-level and also raw zip entry data
* ZIP64 extension for large files
* Zlib, BZIP2, LZMA, XZ, and ZSTD compression methods
* PKWARE- and Winzip-AES styles password protection
* NTFS timestamp support for UTC last modified, last accessed, and creation dates
* zip archive splitting
* Follow/store symbolic links
* UTF-8, cp437, cp932, cp936 and cp950 filename character set support

%package devel
Summary:        Development files for %{name}
Requires:       %{soname} = %{version}

%description devel
This package contains the C header and CMake config files.

%package -n %{soname}
Summary:        Companion library to zlib-ng for reading and writing ZIP files
Group:          System/Libraries

%description -n %{soname}
%{name} is a ZIP file manipulation library.

It has support for:
* Basic read-write operation on zip archives (adding files and removing
  files) on a high-level and also raw zip entry data
* ZIP64 extension for large files
* Zlib, BZIP2, LZMA, XZ, and ZSTD compression methods
* PKWARE- and Winzip-AES styles password protection
* NTFS timestamp support for UTC last modified, last accessed, and creation dates
* zip archive splitting
* Follow/store symbolic links
* UTF-8, cp437, cp932, cp936 and cp950 filename character set support

%if "%{build_flavor}" == ""
%if ! 0%{?debug_build} && ! 0%{?asan_build}
%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{soname} = %{version}-%{release}
Requires:       cmake >= 3.21
Requires:       coreutils
Requires:       grep
Requires:       sed

%description tests
The upstream minizip-ng test suite, run against the installed library
with the minizip and minigzip copies that this package ships.

Run %{_libexecdir}/minizip-ng-tests/run to execute the suite against the
installed package and print a pass, fail and skip summary.
%endif
%endif

%prep
%autosetup -p1 -n %{pkg_name}-%{version}

%build
%cmake \
    -DMZ_COMPAT:BOOL=%{compat_mode} \
    -DSKIP_INSTALL_BINARIES:BOOL=ON \
    -DMZ_SIGNING:BOOL=ON  \
    -DMZ_FORCE_FETCH_LIBS:BOOL=OFF \
    -DMZ_BUILD_TESTS:BOOL=ON \
    -DMZ_BUILD_UNIT_TESTS:BOOL=ON

%cmake_build

%if "%{build_flavor}" == ""
%if ! 0%{?debug_build} && ! 0%{?asan_build}
# Build the test executables a second time without a build tree RPATH so
# that the installed copies resolve the library from the system library
# directory.
cd ..
# gtest records __FILE__ and debug info in the shipped binaries; map the
# build tree to a stable debug path so no build path leaks into the
# payload.
testsprefix=/usr/src/debug/%{name}-%{version}
export CFLAGS="${CFLAGS:-%{optflags}} -ffile-prefix-map=$PWD=$testsprefix"
export CXXFLAGS="${CXXFLAGS:-%{optflags}} -ffile-prefix-map=$PWD=$testsprefix"
%cmake -B ../build-tests \
    -DCMAKE_SKIP_BUILD_RPATH:BOOL=ON \
    -DMZ_COMPAT:BOOL=%{compat_mode} \
    -DSKIP_INSTALL_BINARIES:BOOL=ON \
    -DMZ_SIGNING:BOOL=ON \
    -DMZ_FORCE_FETCH_LIBS:BOOL=OFF \
    -DMZ_BUILD_TESTS:BOOL=ON \
    -DMZ_BUILD_UNIT_TESTS:BOOL=ON
cd ../build-tests
%cmake_build
%endif
%endif

%install
src=$PWD
%cmake_install

%if "%{build_flavor}" == ""
%if ! 0%{?debug_build} && ! 0%{?asan_build}
testsroot=%{_libexecdir}/minizip-ng-tests
testsbuild=$src/build-tests
install -d "%{buildroot}$testsroot/test/fuzz/unzip_fuzzer_seed_corpus"
install -m 0755 "$testsbuild/minizip" "$testsbuild/minigzip" "%{buildroot}$testsroot/"
install -m 0755 "$testsbuild/test/gtest_minizip" "%{buildroot}$testsroot/test/"
install -m 0644 test/empty.txt test/single.txt test/random.bin test/uniform.bin "%{buildroot}$testsroot/test/"
for seed in tiny bzip2 lzma encrypted_pkcrypt encrypted_wzaes; do
    install -m 0644 "test/fuzz/unzip_fuzzer_seed_corpus/$seed.zip" "%{buildroot}$testsroot/test/fuzz/unzip_fuzzer_seed_corpus/"
done
for f in CTestTestfile.cmake test/CTestTestfile.cmake; do
    out="%{buildroot}$testsroot/$f"
    cp "$testsbuild/$f" "$out"
    sed -i -e "s|$testsbuild|$testsroot|g" -e "s|$src|$testsroot|g" "$out"
    if grep -q -e "$testsbuild" -e "$src" "$out"; then
        echo "build path left in $out" >&2
        exit 1
    fi
done
install -m 0755 %{SOURCE1} "%{buildroot}$testsroot/run"
sed -i -e "s|@LIBDIR@|%{_libdir}|" \
    -e "s|@LICENSEFILE@|%{_datadir}/licenses/%{name}-tests/LICENSE|" \
    "%{buildroot}$testsroot/run"
if grep -q -e '@LIBDIR@' -e '@LICENSEFILE@' "%{buildroot}$testsroot/run"; then
    echo 'runner placeholders not substituted' >&2
    exit 1
fi
%endif
%endif

%check
cd build && ctest --output-on-failure %{version}

%files devel
%license LICENSE
%{_includedir}/minizip*/
%{_libdir}/cmake/minizip*/
%{_libdir}/libminizip*.so
%{_libdir}/pkgconfig/minizip*.pc
%doc *.md
%doc doc/

%ldconfig_scriptlets -n %{soname}

%files -n %{soname}
%license LICENSE
%{_libdir}/libminizip*.so.*

%if "%{build_flavor}" == ""
%if ! 0%{?debug_build} && ! 0%{?asan_build}
%files tests
%license LICENSE
%{_libexecdir}/minizip-ng-tests/
%endif
%endif

%changelog
