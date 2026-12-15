#
# spec file for package kldap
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
%define kpim6_soversion 6_9

%bcond_without released
Name:           kldap
Version:        26.12.0
Release:        0
Summary:        Library to assist working with LDAP directories
License:        LGPL-2.1-or-later
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  cyrus-sasl-devel
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  openldap2-devel
# Voluntarily omitted, QCH doc is sufficient
# BuildRequires:  cmake(KF6DocTools) >= %%{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(Qt6Keychain)

%description
This package contains additional libraries for KDE PIM applications.

%package -n libKPim6LdapCore%{kpim6_soversion}
Summary:        KDE PIM Libraries: LDAP support
Requires:       kldap >= %{version}

%description  -n libKPim6LdapCore%{kpim6_soversion}
This package provides LDAP support for KDE PIM applications

%package -n libKPim6LdapWidgets%{kpim6_soversion}
Summary:        KDE PIM Libraries: LDAP support
Requires:       kldap >= %{version}

%description  -n libKPim6LdapWidgets%{kpim6_soversion}
This package provides LDAP support for KDE PIM applications

%package devel
Summary:        Development files for kldap
Requires:       libKPim6LdapCore%{kpim6_soversion} = %{version}
Requires:       libKPim6LdapWidgets%{kpim6_soversion} = %{version}

%description devel
This package contains necessary include files and libraries needed
to add LDAP support to applications.

%lang_package

%prep
%autosetup -p1 -n kldap-%{version}

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --all-name

%ldconfig_scriptlets -n libKPim6LdapCore%{kpim6_soversion}
%ldconfig_scriptlets -n libKPim6LdapWidgets%{kpim6_soversion}

%files
%{_kf6_debugdir}/kldap.categories
%{_kf6_debugdir}/kldap.renamecategories
%{_kf6_plugindir}/kf6/kio/ldap.so

%files -n libKPim6LdapCore%{kpim6_soversion}
%license LICENSES/*
%{_kf6_libdir}/libKPim6LdapCore.so.*

%files -n libKPim6LdapWidgets%{kpim6_soversion}
%license LICENSES/*
%{_kf6_libdir}/libKPim6LdapWidgets.so.*

%files devel
%{_includedir}/KPim6/KLDAPCore/
%{_includedir}/KPim6/KLDAPWidgets/
%{_kf6_cmakedir}/KPim6LdapCore/
%{_kf6_cmakedir}/KPim6LdapWidgets/
%{_kf6_libdir}/libKPim6LdapCore.so
%{_kf6_libdir}/libKPim6LdapWidgets.so

%files lang -f %{name}.lang

%changelog
