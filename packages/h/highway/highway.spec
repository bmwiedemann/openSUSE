#
# spec file for package highway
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

%ifarch aarch64
# Workaround for 'error: this operation requires the SVE ISA extension'
%define _lto_cflags %nil
%endif

%define lname libhwy1

Name:           highway
Version:        1.4.0
Release:        0
Summary:        C++ library providing SIMD/vector intrinsics
License:        Apache-2.0 OR BSD-3-Clause
Group:          Development/Libraries/C and C++
URL:            https://github.com/google/highway
Source:         https://github.com/google/highway/archive/refs/tags/%version.tar.gz
Source1:        baselibs.conf
Source2:        highway-tests-run
Patch1:         no-forced-inline.diff
Patch2:         avx10_2.patch
Patch3:         gcc16-aarch64.patch
Patch4:         install-tests.patch
BuildRequires:  c++_compiler
BuildRequires:  cmake
BuildRequires:  memory-constraints
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(gtest)

%description
Highway is a C++ library that provides portable SIMD/vector intrinsics.

%package -n %lname
Summary:        Efficient and performance-portable SIMD
Group:          Development/Libraries/C and C++

%description -n %lname
Highway is a C++ library that provides portable SIMD/vector intrinsics.

%package devel
Summary:        Development files for Highway
Group:          Development/Libraries/C and C++
Requires:       %lname = %version

%description devel
Highway is a C++ library that provides portable SIMD/vector intrinsics.

Development files for Highway.

%package devel-doc
Summary:        Documentation for Highway
Group:          Documentation/Other
BuildArch:      noarch

%description devel-doc
Highway is a C++ library that provides portable SIMD/vector intrinsics.

Documentation for Highway development.

%package tests
Summary:        Upstream testsuite for Highway
Requires:       %lname = %version
Requires:       coreutils
Requires:       sed

%description tests
Highway is a C++ library that provides portable SIMD/vector intrinsics.

This package contains the upstream test suite, built against the shared
library. Run %_libexecdir/highway-tests/run to test the installed
library.

%prep
%autosetup -p1

%build
export CFLAGS="%optflags"
%ifarch ppc64 ppc64le
CFLAGS="$CFLAGS -maltivec"
%endif
export CXXFLAGS="$CFLAGS"
%limit_build -m 1400

%cmake \
%ifarch %arm
	-DHWY_CMAKE_ARM7:BOOL=OFF \
%endif
	-DCMAKE_SKIP_RPATH:BOOL=OFF \
	-DCMAKE_SKIP_INSTALL_RPATH:BOOL=ON \
	-DHWY_INSTALL_TESTS:BOOL=ON \
	-DHWY_SYSTEM_GTEST:BOOL=ON
%cmake_build

%install
%cmake_install
install -Dm0755 %SOURCE2 "%buildroot/%_libexecdir/highway-tests/run"
sed -i 's|@LIBDIR@|%_libdir|' "%buildroot/%_libexecdir/highway-tests/run"

%check
export CTEST_PARALLEL_LEVEL=2
%ctest --parallel 2 --verbose || :

%ldconfig_scriptlets -n %lname

%files -n %lname
%_libdir/libhwy*.so.*
%license LICENSE

%files devel
%_includedir/hwy/
%_libdir/libhwy*.so
%_libdir/pkgconfig/*.pc
%_libdir/cmake/

%files devel-doc
%doc README.md g3doc/* hwy/examples/

%files tests
%dir %_libexecdir/highway-tests
%dir %_libexecdir/highway-tests/bin
%_libexecdir/highway-tests/run
%_libexecdir/highway-tests/bin/*

%changelog
