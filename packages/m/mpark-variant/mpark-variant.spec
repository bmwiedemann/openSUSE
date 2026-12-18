#
# spec file for package mpark-variant
#
# Copyright (c) 2018 SUSE LINUX GmbH, Nuernberg, Germany.
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via http://bugs.opensuse.org/
#


Name:           mpark-variant
Version:        1.4.0+20210816.23cb94f
Release:        0
Summary:        C++17 std::variant for C++11/14/17
License:        BSL-1.0
Group:          Development/Libraries/C and C++
URL:            https://github.com/mpark/variant
Source0:        %{name}-%{version}.tar.gz
Source1:        mpark-variant-tests-run
Source2:        mpark-variant-tests-CMakeLists.txt
# Loaded automatically by the OBS rpmlint service; not a build input.
Source3:        mpark-variant.rpmlintrc
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  ninja

%description
MPark.Variant is an implementation of C++17 std::variant for C++11/14/17.

%package devel
Summary:        Development files for %{name}
Provides:       %{name}-static = %{?epoch:%{epoch}:}%{version}-%{release}

%description devel
MPark.Variant is an implementation of C++17 std::variant for C++11/14/17.

%package tests
Summary:        Upstream test suite for MPark.Variant
License:        BSL-1.0 AND BSD-3-Clause
# MPark.Variant is header only: mpark-variant-devel holds the installed
# headers and the CMake config the tests compile against, so it is the
# package under test, not a build-only dependency. This is the header-only
# exception to the no -devel runtime require rule; the maintainer decides.
Requires:       %{name}-devel = %{version}-%{release}
Requires:       cmake
Requires:       coreutils
Requires:       gcc
Requires:       gcc-c++
Requires:       make
Requires:       sed
BuildArch:      noarch

%description tests
The upstream MPark.Variant test suite. The tests are compiled against the
installed headers at run time and run against them. Run
%{_libexecdir}/mpark-variant-tests/run to execute the suite; it prints a
pass/fail/skip summary.

%prep
%autosetup -p1
sed -i 's@lib/@%{_libdir}/@g' CMakeLists.txt

%build
%cmake -G Ninja \
-DCMAKE_BUILD_TYPE=Release \

%ninja_build

%install
cd build
%ninja_install

install -d %{buildroot}%{_libexecdir}/%{name}-tests/3rdparty/googletest/googletest
cp -a %{_builddir}/%{name}-%{version}/test %{buildroot}%{_libexecdir}/%{name}-tests/test
rm -f %{buildroot}%{_libexecdir}/%{name}-tests/test/README.md \
      %{buildroot}%{_libexecdir}/%{name}-tests/test/libcxx.sh
for d in include src cmake; do
  cp -a %{_builddir}/%{name}-%{version}/3rdparty/googletest/googletest/$d \
        %{buildroot}%{_libexecdir}/%{name}-tests/3rdparty/googletest/googletest/
done
cp %{_builddir}/%{name}-%{version}/3rdparty/googletest/CMakeLists.txt \
   %{_builddir}/%{name}-%{version}/3rdparty/googletest/LICENSE \
   %{buildroot}%{_libexecdir}/%{name}-tests/3rdparty/googletest/
cp %{_builddir}/%{name}-%{version}/3rdparty/googletest/googletest/CMakeLists.txt \
   %{buildroot}%{_libexecdir}/%{name}-tests/3rdparty/googletest/googletest/
install -D -m 0644 %{_builddir}/%{name}-%{version}/3rdparty/googletest/LICENSE \
   %{buildroot}%{_licensedir}/%{name}-tests/googletest-LICENSE
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/%{name}-tests/run
install -m 0644 %{SOURCE2} %{buildroot}%{_libexecdir}/%{name}-tests/CMakeLists.txt

%files devel
%doc README.md
%license LICENSE.md
%{_includedir}/mpark
%{_libdir}/cmake/mpark_variant

%files tests
%license LICENSE.md
%license %{_licensedir}/%{name}-tests/googletest-LICENSE
%dir %{_libexecdir}/%{name}-tests
%{_libexecdir}/%{name}-tests/3rdparty
%{_libexecdir}/%{name}-tests/CMakeLists.txt
%{_libexecdir}/%{name}-tests/run
%{_libexecdir}/%{name}-tests/test

%changelog
