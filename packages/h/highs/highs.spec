#
# spec file for package highs
#
# Copyright (c) 2026 SUSE LLC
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

Name:           highs
Version:        1.16.0
Release:        0
Summary:        Linear optimization software
License:        MIT and BSD-3-Clause and Apache-2.0
URL:            https://highs.dev/
Source:         https://github.com/ERGO-Code/HiGHS/archive/refs/tags/v%{version}.tar.gz#/HiGHS-%{version}.tar.gz
BuildRequires:  binutils
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  patchelf

%description
Linear optimization software.

%package -n libhighs-devel
Summary:        Development files for lib%{name}
Requires:       lib%{name}1 = %{version}

%description -n libhighs-devel
Development files for highs linear optimization software.

%package -n libhighs1
Summary:        Library files for %{name}

%description -n libhighs1
Library files for highs linear optimization software.

%prep
%autosetup -p1 -n HiGHS-%{version}

%build
%cmake
%cmake_build

%install
%cmake_install
strip %{buildroot}/usr/bin/*
strip %{buildroot}/usr/lib64/libhighs.so.*
strip %{buildroot}/usr/lib64/libhighs_extras.so
%fdupes %{buildroot}/%{_prefix}
patchelf --remove-rpath %{buildroot}%{_bindir}/highs

%check
%make_build -C build test

%ldconfig_scriptlets -n lib%{name}1

%files
%doc README.md
%license LICENSE.txt THIRD_PARTY_NOTICES.md
%{_bindir}/highs
%{_docdir}/highs

%files -n libhighs1
%{_libdir}/libhighs.so.1*
%{_libdir}/libhighs_extras.so

%files -n libhighs-devel
%{_includedir}/highs
%{_includedir}/highs_export.h
%{_libdir}/pkgconfig/highs.pc
%{_libdir}/cmake/highs
%{_libdir}/libhighs.so

%changelog
