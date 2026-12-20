#
# spec file for package sdbus-cpp
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2021-2024 Luca Boccassi <bluca@debian.org>
# Copyright (c) 2020-2021 RedHat Inc.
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


%global version_major 2
%global version_minor 4
%global version_micro 0

Name:           sdbus-cpp
Version:        %{version_major}.%{version_minor}.%{version_micro}
Release:        0
Summary:        High-level C++ D-Bus library
License:        LGPL-2.1-only
Group:          Development/Libraries/C and C++

URL:            https://github.com/Kistler-Group/sdbus-cpp
Source0:        %{url}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        %{name}-tests-run

BuildRequires:  cmake >= 3.12
BuildRequires:  gcc-c++
BuildRequires:  gmock >= 1.12.1
BuildRequires:  pkgconfig(libsystemd) >= 236

%description
High-level C++ D-Bus library for Linux designed to provide easy-to-use
yet powerful API in modern C++

%package -n libsdbus-c++2
Summary:        Shared library for %{name}
Group:          Development/Libraries/C and C++

%description -n libsdbus-c++2
Shared library files for %{name}.

%package devel
Summary:        Development files for %{name}
Group:          Development/Libraries/C and C++
Requires:       libsdbus-c++2 = %{version}

%description devel
CMake, pkg-config, headers and other development files for %{name}.

%package devel-doc
Summary:        Developer documentation for %{name}
Group:          Development/Libraries/C and C++
BuildArch:      noarch
BuildRequires:  doxygen

%description devel-doc
READMEs and generated doxygen documentation for %{name}

%package xml2cpp
Summary:        Stub code generator for sdbus-c++
Group:          Development/Libraries/C and C++
Requires:       libsdbus-c++2 = %{version}
BuildRequires:  pkgconfig(expat)

%description xml2cpp
The stub code generator for generating the adapter and proxy interfaces
out of the D-Bus IDL XML description.

%package tests
Summary:        Upstream testsuite for %{name}
Group:          Development/Libraries/C and C++
Requires:       /bin/sh
Requires:       coreutils
Requires:       dbus-1-daemon
Requires:       gawk
Requires:       grep
Requires:       libsdbus-c++2 = %{version}-%{release}
Requires:       sed

%description tests
The upstream unit and integration tests for sdbus-c++, built from the
same sources as the library. Run %{_libexecdir}/sdbus-cpp-tests/run to
exercise the library; the integration tests load the installed shared
library over a private D-Bus system bus, and the unit tests cover the
library internals.

%prep
%autosetup -n %{name}-%{version}

%build
# The test binaries embed __FILE__ strings; map the build root so the
# installed payload carries no build tree paths. Older codestreams ship
# gmock 1.12.1, so keep that minimum and use the system gmock.
export CXXFLAGS="${CXXFLAGS:-%{optflags}} -fmacro-prefix-map=%{_builddir}=."
%cmake . \
    -DCMAKE_INSTALL_DOCDIR=/usr/share/doc/packages/sdbus-c++ \
    -DCMAKE_BUILD_TYPE=Release \
    -DBUILD_CODE_GEN=ON \
    -DSDBUSCPP_BUILD_CODEGEN=ON \
    -DSDBUSCPP_BUILD_DOCS=ON \
    -DSDBUSCPP_BUILD_DOXYGEN_DOCS=ON \
    -DSDBUSCPP_BUILD_TESTS=ON \
    -DSDBUSCPP_GOOGLETEST_VERSION=1.12.1 \
    -DSDBUSCPP_TESTS_INSTALL_PATH=%{_libexecdir}/sdbus-cpp-tests/bin
%cmake_build
%cmake_build docs

%install
%cmake_install
# The tests run on a private bus and need no system bus policy.
test -f %{buildroot}%{_sysconfdir}/dbus-1/system.d/org.sdbuscpp.integrationtests.conf || { echo "dbus policy file not installed" >&2; exit 1; }
rm -f %{buildroot}%{_sysconfdir}/dbus-1/system.d/org.sdbuscpp.integrationtests.conf
install -Dpm 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/sdbus-cpp-tests/run

%post -n libsdbus-c++2 -p /sbin/ldconfig

%postun -n libsdbus-c++2 -p /sbin/ldconfig

%files -n libsdbus-c++2
%license COPYING
%{_libdir}/libsdbus-c++.so.*

%files devel
%dir %{_libdir}/cmake/sdbus-c++
%dir %{_libdir}/cmake/sdbus-c++-tools
%dir %{_docdir}/sdbus-c++
%doc %{_docdir}/sdbus-c++/AUTHORS
%doc %{_docdir}/sdbus-c++/ChangeLog
%doc %{_docdir}/sdbus-c++/NEWS
%doc %{_docdir}/sdbus-c++/README
%doc %{_docdir}/sdbus-c++/COPYING
%{_libdir}/cmake/sdbus-c++/*
%{_libdir}/cmake/sdbus-c++-tools/*
%{_libdir}/pkgconfig/sdbus-c++*
%{_libdir}/libsdbus-c++.so
%{_includedir}/*

%files devel-doc
%dir %{_docdir}/sdbus-c++
%doc %{_docdir}/sdbus-c++/README.md
%doc %{_docdir}/sdbus-c++/sdbus-c++-class-diagram.png
%doc %{_docdir}/sdbus-c++/sdbus-c++-class-diagram.uml
%doc %{_docdir}/sdbus-c++/systemd-dbus-config.md
%doc %{_docdir}/sdbus-c++/using-sdbus-c++.md
%license COPYING

%files xml2cpp
%{_bindir}/sdbus-c++-xml2cpp
%license COPYING

%files tests
%license COPYING
%{_libexecdir}/sdbus-cpp-tests/

%changelog
