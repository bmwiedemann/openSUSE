#
# spec file for package spatialindex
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


%global __requires_exclude ^libgtest\.so\.
Name:           spatialindex
Version:        2.1.0
Release:        0
# Keep the vendored gtest private to -tests: its generic soname must
# not resolve outside the paths the runner sets up.
%global __provides_exclude_from ^%{_libexecdir}/%{name}-tests/bin/libgtest\.so\.
Summary:        A library for spatial indexing
License:        MIT
URL:            https://libspatialindex.org/
Source0:        https://github.com/libspatialindex/libspatialindex/releases/download/%{version}/spatialindex-src-%{version}.tar.bz2
Source1:        https://github.com/libspatialindex/libspatialindex/releases/download/%{version}/spatialindex-src-%{version}.tar.bz2.sha512sum
Source2:        run
# PATCH-FIX-UPSTREAM https://github.com/libspatialindex/libspatialindex/issues/276 - QGIS broken
Patch1:         https://github.com/libspatialindex/libspatialindex/commit/26412fccfd2e1a4a44c3253983ca51d6775d44ca.patch
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig

%description
An extensible framework that will support robust spatial indexing methods.

Support for sophisticated spatial queries. Range, point location, nearest
neighbor and k-nearest neighbor as well as parametric queries (defined by
spatial constraints) should be easy to deploy and run.

Easy to use interfaces for inserting, deleting and updating information.

Wide variety of customization capabilities. Basic index and storage
characteristics like the page size, node capacity, minimum fan-out, splitting
algorithm, etc. should be easy to customize.

Index persistence. Internal memory and external memory structures should be
supported. Clustered and non-clustered indices should be easy to be persisted.

%package -n lib%{name}8
Summary:        A library for spatial indexing
License:        MIT

%description -n lib%{name}8
libspatialindex provides a general framework for developing spatial indices.
Currently it defines generic interfaces, provides simple main memory and disk
based storage managers and a robust implementation of an R*-tree, an MVR-tree
and a TPR-tree.

%package        devel
Summary:        Development files for %{name}
License:        MIT
Requires:       lib%{name}8 = %{version}
Provides:       lib%{name}-devel = %{version}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package        tests
Summary:        Upstream testsuite for %{name}
License:        MIT AND BSD-3-Clause
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       lib%{name}8 = %{version}
Requires:       sed

%description    tests
The upstream functional test programs for libspatialindex. They build
R-tree and MVR-tree indexes, compare the query results against an
exhaustive search, and exercise the C API.

Run the installed tests with:
  %{_libexecdir}/%{name}-tests/run

%prep
%autosetup -n %{name}-src-%{version} -p1

%build
# Relative LIB/INCLUDE_INSTALL_DIR: upstream .pc template prefixes them
# with ${prefix}, absolute paths yield double slashes (rpmlint E)
%cmake -DLIB_INSTALL_DIR:PATH=%{_lib} -DINCLUDE_INSTALL_DIR:PATH=include -DBUILD_TESTING=ON
%cmake_build
# Second tree without build RPATH, so the installed tests load the
# installed library (the runner sets LD_LIBRARY_PATH).
cd %{_builddir}/%{name}-src-%{version}
# Map the source root out of __FILE__ strings and debug info.
%global tests_prefix_flags -ffile-prefix-map=%{_builddir}/%{name}-src-%{version}=. -fmacro-prefix-map=%{_builddir}/%{name}-src-%{version}=.
# FIXME: you should use the %%cmake macros
cmake -S . -B tests-build -DCMAKE_BUILD_TYPE=RelWithDebInfo -DBUILD_SHARED_LIBS=ON \
    -DBUILD_STATIC_LIBS=OFF -DBUILD_TESTING=ON -DCMAKE_SKIP_BUILD_RPATH=ON \
    -DCMAKE_EXE_LINKER_FLAGS="%{?build_ldflags} -Wl,--as-needed -Wl,--no-undefined -Wl,-z,now" \
    -DCMAKE_SHARED_LINKER_FLAGS="%{?build_ldflags} -Wl,--as-needed -Wl,--no-undefined -Wl,-z,now" \
    -DCMAKE_MODULE_LINKER_FLAGS="%{?build_ldflags} -Wl,--as-needed" \
    -DCMAKE_C_FLAGS="%{?build_cflags}%{!?build_cflags:%{optflags}} %{tests_prefix_flags}" \
    -DCMAKE_CXX_FLAGS="%{?build_cflags}%{!?build_cflags:%{optflags}} %{tests_prefix_flags}"
# FIXME: you should use the %%cmake macros
cmake --build tests-build

%check
%ctest

%install
%cmake_install
testsdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d "$testsdir/bin"
for b in \
    test-geometry-Intersection \
    test-rtree-Exhaustive \
    test-rtree-Generator \
    test-rtree-RTreeBulkLoad \
    test-rtree-RTreeLoad \
    test-rtree-RTreeQuery \
    test-mvrtree-Exhaustive \
    test-mvrtree-Generator \
    test-mvrtree-MVRTreeLoad \
    test-mvrtree-MVRTreeQuery ; do
    install -m 0755 "tests-build/test/$b" "$testsdir/bin/$b"
done
install -m 0755 "tests-build/bin/libsidxtest" "$testsdir/bin/libsidxtest"
# libsidxtest needs the shared gtest at run time.
gtest_lib=$(find tests-build/lib -maxdepth 1 -name 'libgtest.so.*' -type f | head -n 1)
test -n "$gtest_lib" || { echo "libgtest.so not found" >&2; exit 1; }
install -m 0644 "$gtest_lib" "$testsdir/bin/$(basename "$gtest_lib")"
for d in geometry/test1 rtree/test1 rtree/test2 rtree/test3 rtree/test4 mvrtree/test1 mvrtree/test2 ; do
    install -d "$testsdir/$d"
    install -m 0755 "test/$d/run" "$testsdir/$d/run"
done
install -m 0755 "%{SOURCE2}" "$testsdir/run"
grep -q '@LIBDIR@' "$testsdir/run" || { echo "LIBDIR placeholder missing in run" >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|' "$testsdir/run"
# gtest ships no separate license file; keep its source-header notice.
gtest_src=$(find test/gtest -name gtest-all.cc | head -n 1)
test -n "$gtest_src" || { echo "gtest-all.cc not found" >&2; exit 1; }
sed -n '1,31p' "$gtest_src" > gtest.LICENSE
grep -q 'Redistribution and use in source and binary forms' gtest.LICENSE || {
    echo "gtest license header not found" >&2; exit 1; }

%ldconfig_scriptlets -n lib%{name}8

%files -n lib%{name}8
%license COPYING
%{_libdir}/*.so.8*

%files devel
%license COPYING
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/cmake/libspatialindex/
%{_libdir}/pkgconfig/libspatialindex.pc

%files tests
%license COPYING
%license gtest.LICENSE
%{_libexecdir}/%{name}-tests/

%changelog
