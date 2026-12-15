#
# spec file for package jsoncpp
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


%define sover   27
Name:           jsoncpp
Version:        1.9.8
Release:        0
Summary:        C++ library that allows manipulating with JSON
License:        MIT
URL:            https://github.com/open-source-parsers/jsoncpp
Source0:        https://github.com/open-source-parsers/%{name}/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        jsoncpp-tests-run
Source99:       baselibs.conf
# PATCH-FIX-UPSTREAM jsoncpp-i586-float-precision.patch gh#open-source-parsers/jsoncpp#1700
# - make the ValueTest/objects float check robust against x87 excess precision (i586 FTBFS)
Patch0:         jsoncpp-i586-float-precision.patch
# PATCH-FIX-UPSTREAM jsoncpp-tests-relpath.patch
# - make the shipped test binaries record relative __FILE__ names so no
#   build path leaks in, including on gcc 7 which lacks -ffile-prefix-map
Patch1:         jsoncpp-tests-relpath.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  python3-base
%{?suse_build_hwcaps_libs}

%description
JSON is a lightweight data-interchange format. It can represent numbers,
strings, ordered sequences of values, and collections of name/value pairs.

JsonCpp is a C++ library that allows manipulating JSON values, including
serialization and deserialization to and from strings. It can also preserve
existing comment in unserialization/serialization steps, making it a convenient
format to store user input files.

%package devel
Summary:        Development files for %{name}
Requires:       lib%{name}%{sover} = %{version}

%description devel
JSON is a lightweight data-interchange format. It can represent numbers,
strings, ordered sequences of values, and collections of name/value pairs.

JsonCpp is a C++ library that allows manipulating JSON values, including
serialization and deserialization to and from strings. It can also preserve
existing comment in unserialization/serialization steps, making it a convenient
format to store user input files.

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       lib%{name}%{sover} = %{version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       python3
Requires:       sed

%description tests
The upstream test suite for jsoncpp: the C++ unit tests and the JSON
parser/writer data driven tests. It runs against the installed library.

Run it with:
  %{_libexecdir}/jsoncpp-tests/run

%package -n lib%{name}%{sover}
Summary:        Shared library for %{name}

%description -n lib%{name}%{sover}
JSON is a lightweight data-interchange format. It can represent numbers,
strings, ordered sequences of values, and collections of name/value pairs.

JsonCpp is a C++ library that allows manipulating JSON values, including
serialization and deserialization to and from strings. It can also preserve
existing comment in unserialization/serialization steps, making it a convenient
format to store user input files.

%prep
%autosetup -p1

%build
%meson --buildtype=release
%meson_build
# Build the test programs in a separate CMake tree without a build-tree
# RPATH so they can be installed and run against the installed library.
# They are test only; the build-time test run is unchanged.
# GCC < 8 (e.g. SLE 15) has no -ffile-prefix-map, so add it only when the
# compiler accepts it; Patch1 keeps __FILE__ relative on those compilers.
test_cxxflags="-g0"
if echo | c++ -Werror -ffile-prefix-map=%{_builddir}=. -E -x c++ - >/dev/null 2>&1; then
  test_cxxflags="$test_cxxflags -ffile-prefix-map=%{_builddir}=."
fi
cmake -S %{_builddir}/%{name}-%{version} -B %{_builddir}/%{name}-%{version}/cmake-tests \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_CXX_FLAGS="$test_cxxflags" \
  -DJSONCPP_WITH_TESTS=ON \
  -DJSONCPP_WITH_POST_BUILD_UNITTEST=OFF \
  -DCMAKE_SKIP_BUILD_RPATH=ON
cmake --build %{_builddir}/%{name}-%{version}/cmake-tests \
  --target jsoncpp_test jsontestrunner_exe -- %{?_smp_mflags}

%install
%meson_install
pushd %{buildroot}%{_includedir}/json/
# From 1.9.1 to 1.9.2, features.h has been renamed json_features.h
# so, create a symlink for compatibility
ln -s json_features.h features.h
# From 1.9.2 to 1.9.3, autolink.h has been dropped and config.h must be used
# so, create a symlink for compatibility
ln -s config.h autolink.h
popd

testdir=%{buildroot}%{_libexecdir}/jsoncpp-tests
install -d "$testdir/bin" "$testdir/data" "$testdir/jsonchecker"
install -m 0755 cmake-tests/bin/jsoncpp_test "$testdir/bin/"
install -m 0755 cmake-tests/bin/jsontestrunner_exe "$testdir/bin/jsontestrunner"
%{__strip} --strip-unneeded "$testdir/bin/jsoncpp_test" "$testdir/bin/jsontestrunner"
cp -a test/data/. "$testdir/data/"
cp -a test/jsonchecker/. "$testdir/jsonchecker/"
install -m 0644 test/runjsontests.py "$testdir/runjsontests.py"
install -m 0755 %{SOURCE1} "$testdir/run"
grep -q '@LIBDIR@' "$testdir/run" || { echo '@LIBDIR@ not in $testdir/run' >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|' "$testdir/run"

%check
%meson_test

%ldconfig_scriptlets -n lib%{name}%{sover}

%files -n lib%{name}%{sover}
%license LICENSE
%{_libdir}/lib%{name}.so.%{sover}*

%files devel
%license LICENSE
%doc AUTHORS README.md
%dir %{_libdir}/cmake/%{name}/
%dir %{_libdir}/cmake
%{_libdir}/pkgconfig/%{name}.pc
%{_libdir}/cmake/%{name}/%{name}Config.cmake
%{_libdir}/cmake/%{name}/%{name}-namespaced-targets.cmake
%{_libdir}/lib%{name}.so
%{_includedir}/json/

%files tests
%license LICENSE
%dir %{_libexecdir}/jsoncpp-tests
%dir %{_libexecdir}/jsoncpp-tests/bin
%dir %{_libexecdir}/jsoncpp-tests/data
%dir %{_libexecdir}/jsoncpp-tests/jsonchecker
%{_libexecdir}/jsoncpp-tests/run
%{_libexecdir}/jsoncpp-tests/runjsontests.py
%{_libexecdir}/jsoncpp-tests/bin/jsoncpp_test
%{_libexecdir}/jsoncpp-tests/bin/jsontestrunner
%{_libexecdir}/jsoncpp-tests/data/*
%{_libexecdir}/jsoncpp-tests/jsonchecker/*

%changelog
