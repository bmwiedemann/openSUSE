#
# spec file for package kimap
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


%define kf6_version 6.27.0
%define qt6_version 6.9.0
#
%define kpim6_soversion 6_9
#
%bcond_without released
Name:           kimap
Version:        26.12.0
Release:        0
Summary:        Library to assist working with IMAP servers
License:        LGPL-2.1-or-later
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  cyrus-sasl-devel
BuildRequires:  fdupes
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Mime) >= %{kf6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
Obsoletes:      libKPim6IMAP6-lang <= %{version}

%description
KIMAP provides libraries to interface and communicate with
IMAP mail servers.

%package -n libKPim6IMAP%{kpim6_soversion}
Summary:        Library to assist working with IMAP servers
# Modules used for authentication
Requires:       cyrus-sasl-crammd5
Requires:       cyrus-sasl-digestmd5
Requires:       cyrus-sasl-gssapi
Requires:       cyrus-sasl-plain
Requires:       kimap >= %{version}
Requires:       sasl2-kdexoauth2
Obsoletes:      libKF5IMAP5 < %{version}
Obsoletes:      libKPim5IMAP5 < %{version}
Obsoletes:      libKPim5IMAP5-lang < %{version}

%description  -n libKPim6IMAP%{kpim6_soversion}
This package provides the core library to interface and communicate with
IMAP mail servers.

%package devel
Summary:        Development files for kimap
Requires:       cyrus-sasl-devel
Requires:       libKPim6IMAP%{kpim6_soversion} = %{version}
Requires:       cmake(KF6CoreAddons) >= %{kf6_version}
Requires:       cmake(KF6Mime) >= %{kf6_version}

%description devel
This package contains development headers to add IMAP support to PIM
applications.

%lang_package

%prep
%autosetup -p1 -n kimap-%{version}

%build
%global _lto_cflags %{_lto_cflags} -ffat-lto-objects

%cmake_kf6 \
  -DBUILD_TESTING:BOOL=TRUE

%kf6_build

%install
%kf6_install

%fdupes %{buildroot}%{_includedir}

%find_lang %{name} --all-name

%ldconfig_scriptlets -n libKPim6IMAP%{kpim6_soversion}

%files
%{_kf6_debugdir}/*.categories
%{_kf6_debugdir}/*.renamecategories

%files -n libKPim6IMAP%{kpim6_soversion}
%license LICENSES/*
%{_kf6_libdir}/libKPim6IMAP.so.*

%files devel
%{_includedir}/KPim6/KIMAP/
%{_includedir}/KPim6/KIMAPTest/
%{_kf6_cmakedir}/KPim6IMAP/
%{_kf6_libdir}/libKPim6IMAP.so
%{_kf6_libdir}/libkimaptest6.a

%files lang -f %{name}.lang

%changelog
