#
# spec file for package akonadi-contacts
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


%define kf6_version 6.30.0
%define qt6_version 6.9.0
#
%define kpim6_version 6.9.0
%define kpim6_soversion 6_9
%define ktextaddons_version 2.2.0
#
%bcond_without released
Name:           akonadi-contacts
Version:        26.12.0
Release:        0
Summary:        KDE PIM Libraries for Akonadi Contacts
License:        LGPL-2.1-or-later
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6Codecs) >= %{kf6_version}
BuildRequires:  cmake(KF6Completion) >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6Contacts) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Mime) >= %{kf6_version}
BuildRequires:  cmake(KF6Prison) >= %{kf6_version}
BuildRequires:  cmake(KF6Service) >= %{kf6_version}
BuildRequires:  cmake(KF6TextTemplate) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextUtils) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KPim6Akonadi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6GrantleeTheme) >= %{kpim6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
Provides:       akonadi-contact = %{version}
Obsoletes:      akonadi-contact < %{version}

%description
This package provides a library used for handling personal contacts,
as part of the KDE Personal Information Management (PIM) software.

%package -n libKPim6AkonadiContactCore%{kpim6_soversion}
Summary:        Library for personal contact handling
Requires:       akonadi-contacts >= %{version}
Obsoletes:      akonadi-contact-lang < %{version}
Obsoletes:      akonadi-socialutils < %{version}
Obsoletes:      akonadi-socialutils-devel < %{version}
Obsoletes:      kdepim-apps-libs <= 20.08.3
Obsoletes:      kdepim-apps-libs-lang <= 20.08.3
Obsoletes:      libKF5AkonadiContact5 < %{version}
Obsoletes:      libKPim5AkonadiContact5 < %{version}

%description -n libKPim6AkonadiContactCore%{kpim6_soversion}
This package provides a library used for handling personal contacts,
as part of the KDE Personal Information Management (PIM) software.

%package -n libKPim6AkonadiContactWidgets%{kpim6_soversion}
Summary:        Library for personal contact handling
Requires:       akonadi-contacts >= %{version}
Obsoletes:      libKF5ContactEditor5 < %{version}
Obsoletes:      libKPim5ContactEditor5 < %{version}

%description -n libKPim6AkonadiContactWidgets%{kpim6_soversion}
This package provides a library used for handling personal contacts,
as part of the KDE Personal Information Management (PIM) software.

%package -n akonadi-plugin-contacts
Summary:        Plugins for personal contact handling
Requires:       akonadi-contacts >= %{version}

%description -n akonadi-plugin-contacts
This package provides plugins required by PIM applications to read and write contact data.

%package devel
Summary:        KDE PIM Libraries: Build Environment
Requires:       libKPim6AkonadiContactCore%{kpim6_soversion} = %{version}
Requires:       libKPim6AkonadiContactWidgets%{kpim6_soversion} = %{version}
Requires:       cmake(KF6Contacts) >= %{kf6_version}
Requires:       cmake(KPim6Akonadi) >= %{kpim6_version}
Requires:       cmake(KPim6AkonadiContactCore) >= %{kpim6_version}
Requires:       cmake(KPim6GrantleeTheme) >= %{kpim6_version}
Requires:       cmake(Qt6Widgets) >= %{qt6_version}
Obsoletes:      akonadi-contact-devel < %{version}
Obsoletes:      kdepim-apps-libs-devel <= 20.08.3

%description devel
This package contains all necessary include files and libraries needed
to develop KDE PIM applications.

%lang_package

%prep
%autosetup -p1

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --all-name

%ldconfig_scriptlets -n libKPim6AkonadiContactCore%{kpim6_soversion}
%ldconfig_scriptlets -n libKPim6AkonadiContactWidgets%{kpim6_soversion}

%files
%{_kf6_datadir}/akonadi/contact/
%{_kf6_debugdir}/akonadi-contacts.categories
%{_kf6_debugdir}/akonadi-contacts.renamecategories

%files -n libKPim6AkonadiContactCore%{kpim6_soversion}
%license LICENSES/*
%{_kf6_libdir}/libKPim6AkonadiContactCore.so.*

%files -n libKPim6AkonadiContactWidgets%{kpim6_soversion}
%{_kf6_libdir}/libKPim6AkonadiContactWidgets.so.*

%files -n akonadi-plugin-contacts
%{_kf6_plugindir}/akonadi_serializer_addressee.so
%{_kf6_plugindir}/akonadi_serializer_contactgroup.so
%dir %{_kf6_sharedir}/akonadi
%dir %{_kf6_sharedir}/akonadi/plugins
%dir %{_kf6_sharedir}/akonadi/plugins/serializer
%{_kf6_sharedir}/akonadi/plugins/serializer/akonadi_serializer_addressee.desktop
%{_kf6_sharedir}/akonadi/plugins/serializer/akonadi_serializer_contactgroup.desktop

%files devel
%{_includedir}/KPim6/AkonadiContactCore/
%{_includedir}/KPim6/AkonadiContactWidgets/
%{_kf6_cmakedir}/KPim6AkonadiContactCore/
%{_kf6_cmakedir}/KPim6AkonadiContactWidgets/
%{_kf6_libdir}/libKPim6AkonadiContactCore.so
%{_kf6_libdir}/libKPim6AkonadiContactWidgets.so
%{_kf6_libdir}/libKPim6AkonadiContactWidgets.so

%files lang -f %{name}.lang

%changelog
