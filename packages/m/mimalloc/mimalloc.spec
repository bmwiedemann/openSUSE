#
# spec file for package mimalloc
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2020, Martin Hauke <mardnh@gmx.de>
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


%global sover   3
%global libname libmimalloc%{sover}
%global mi_test_cflags %{optflags}
%if 0%{?suse_version} > 1500
%global mi_test_cflags %{mi_test_cflags} -ffile-prefix-map=%{_builddir}/%{name}-%{version}=.
%endif
Name:           mimalloc
Version:        3.6.0
Release:        0
Summary:        A compact general purpose allocator
License:        MIT
Group:          Development/Libraries/C and C++
URL:            https://github.com/microsoft/mimalloc
Source:         https://github.com/microsoft/mimalloc/archive/v%{version}.tar.gz
Source1:        mimalloc-tests-run
BuildRequires:  cmake
BuildRequires:  gcc-c++

%description
This is a general purpose allocator. It is a drop-in replacement for
malloc and can be used in other programs without code changes.

Performance characteristics in comparison to allocators like tcmalloc 2.7,
jemalloc 5.2.1 and glibc 2.31 is favorable, with generally 6%% or better in
timing, depending on the particular workload.

%package -n %{libname}
Summary:        A compact general purpose allocator
Group:          System/Libraries
Obsoletes:      libmimalloc2_0

%description -n %{libname}
This is a general purpose allocator. It is a drop-in replacement for
malloc and can be used in other programs without code changes.

Performance characteristics in comparison to allocators like tcmalloc 2.7,
jemalloc 5.2.1 and glibc 2.31 is favorable, with generally 6%% or better in
timing, depending on the particular workload.

%package devel
Summary:        Development files for mimalloc
Group:          Development/Libraries/C and C++
Requires:       %{libname} = %{version}

%description devel
This is a general purpose allocator.
It is a drop-in replacement for malloc and can be used in other
programs without code changes.

This subpackage contains libraries and header files for developing
applications that want to make use of mimalloc.

%package tests
Summary:        Upstream test suite for mimalloc
Group:          Development/Libraries/C and C++
Requires:       %{libname} = %{version}-%{release}
Requires:       coreutils

%description tests
The upstream API, stress and fork tests for mimalloc. They run against
the installed libmimalloc shared library. Run the installed
mimalloc-tests/run script to execute the suite.

%prep
%autosetup -p1

%build
cmake -S . -B tests-build \
  -DCMAKE_BUILD_TYPE=RelWithDebInfo \
  -DCMAKE_C_FLAGS="%{mi_test_cflags}" \
  -DCMAKE_CXX_FLAGS="%{mi_test_cflags}" \
  -DCMAKE_SKIP_BUILD_RPATH=ON \
%ifarch aarch64
  -DMI_NO_OPT_ARCH=ON \
%endif
  -DMI_INSTALL_TOPLEVEL=ON \
  -DMI_BUILD_OBJECT=OFF \
  -DMI_BUILD_STATIC=OFF
cmake --build tests-build --parallel
%cmake \
%ifarch aarch64
  -DMI_NO_OPT_ARCH=ON \
%endif
  -DMI_INSTALL_TOPLEVEL=ON \
  -DMI_BUILD_OBJECT=OFF \
  -DMI_BUILD_STATIC=OFF
%make_build

%check
%ctest

%install
%cmake_install
install -d %{buildroot}%{_libexecdir}/mimalloc-tests/bin
for t in api api-fill stress stress-heaps stress-subprocs profile pprof fork stress-dynamic ; do
  test -x "tests-build/mimalloc-test-$t" || { echo "missing test binary: tests-build/mimalloc-test-$t" >&2 ; exit 1 ; }
  install -m0755 "tests-build/mimalloc-test-$t" %{buildroot}%{_libexecdir}/mimalloc-tests/bin/
done
install -m0755 %{SOURCE1} %{buildroot}%{_libexecdir}/mimalloc-tests/run
sed -i 's|@LIBDIR@|%{_libdir}|g' %{buildroot}%{_libexecdir}/mimalloc-tests/run
if grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/mimalloc-tests/run ; then
  echo "libdir placeholder not substituted in the test runner" >&2 ; exit 1
fi

%ldconfig_scriptlets -n %{libname}

%files -n %{libname}
%license LICENSE
%doc readme.md
%{_libdir}/lib%{name}.so.*

%files devel
%{_libdir}/lib%{name}.so
%{_libdir}/cmake/%{name}/
%{_libdir}/pkgconfig/%{name}.pc
%{_includedir}/*

%files tests
%license LICENSE
%{_libexecdir}/mimalloc-tests/

%changelog
