#
# spec file for package akonadi-calendar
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
#
%bcond_without kde_python_bindings
%bcond_without released
Name:           akonadi-calendar
Version:        26.12.0
Release:        0
Summary:        Akonadi calendar integration
License:        LGPL-2.1-or-later
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6CalendarCore) >= %{kf6_version}
BuildRequires:  cmake(KF6Codecs) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Mime) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KPim6Akonadi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6AkonadiContactCore) >= %{kpim6_version}
BuildRequires:  cmake(KPim6AkonadiMime) >= %{kpim6_version}
BuildRequires:  cmake(KPim6IdentityManagementCore) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Libkleo) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MailTransport) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MessageComposer) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MessageCore) >= %{kpim6_version}
Obsoletes:      libKPim6AkonadiCalendar6-lang <= %{version}
# SECTION bindings
%if %{with kde_python_bindings}
BuildRequires:  python3-akonadi >= %{kpim6_version}
BuildRequires:  python3-build
BuildRequires:  python3-devel >= 3.9
BuildRequires:  python3-kf6-kcalendarcore >= %{kf6_version}
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  cmake(PySide6)
BuildRequires:  cmake(Shiboken6)
%endif
# /SECTION
# It can only build on the same platforms as Qt Webengine
ExclusiveArch:  x86_64 %{x86_64} aarch64 riscv64

%description
This library provides calendar integration for Akonadi based Applications.

%package -n libKPim6AkonadiCalendarCore%{kpim6_soversion}
Summary:        KDE PIM Libraries: AkonadiCalendar
Obsoletes:      libKPim6AkonadiCalendarCore6 < %{version}
Requires:       akonadi-calendar >= %{version}

%description -n libKPim6AkonadiCalendarCore%{kpim6_soversion}
This library provides calendar integration for Akonadi based applications.
This library is provides the core integration.

%package -n libKPim6AkonadiCalendar%{kpim6_soversion}
Summary:        KDE PIM Libraries: AkonadiCalendar
Requires:       akonadi-calendar >= %{version}
Requires:       libKPim6AkonadiCalendarCore%{kpim6_soversion} = %{version}
Obsoletes:      libKF5AkonadiCalendar5 < %{version}
Obsoletes:      libKPim5AkonadiCalendar5 < %{version}
Obsoletes:      libKPim5AkonadiCalendar5-lang < %{version}
Obsoletes:      libKPim6AkonadiCalendar6 < %{version}

%description -n libKPim6AkonadiCalendar%{kpim6_soversion}
This library provides calendar integration for Akonadi based Applications.

%package -n akonadi-plugin-calendar
Summary:        Akonadi calendar integration - serializer plugin
Requires:       libKPim6AkonadiCalendar%{kpim6_soversion} = %{version}
Requires:       libKPim6AkonadiCalendarCore%{kpim6_soversion} = %{version}

%description -n akonadi-plugin-calendar
This package provides plugins required by PIM applications to read and write calendar data.

%package -n kalendarac
Summary:        Reminder daemon client
# Moved from kalendar 1.0.0 to akonadi-calendar
Obsoletes:      kalendar = 1.0.0

%description -n kalendarac
Kalendarac is a reminder daemon client for calendar events.

%package devel
Summary:        KDE PIM Libraries: Build Environment
Requires:       libKPim6AkonadiCalendar%{kpim6_soversion} = %{version}
Requires:       libKPim6AkonadiCalendarCore%{kpim6_soversion} = %{version}
Requires:       cmake(KF6CalendarCore) >= %{kf6_version}
Requires:       cmake(KF6I18n) >= %{kf6_version}
Requires:       cmake(KF6WidgetsAddons) >= %{kf6_version}
Requires:       cmake(KPim6Akonadi) >= %{kpim6_version}
Requires:       cmake(KPim6IdentityManagementCore) >= %{kpim6_version}
Obsoletes:      akonadi5-calendar-devel < %{version}
Provides:       akonadi5-calendar-devel = %{version}

%description devel
Development package for akonadi-calendar.

%if %{with kde_python_bindings}
%package -n python3-akonadi-calendar
Summary:        Python bindings for akonadi-calendar
Requires:       python3-akonadi >= %{kpim6_version}
Requires:       python3-kf6-kcalendarcore >= %{kf6_version}

%description -n python3-akonadi-calendar
This package provides Python bindings for akonadi-calendar.
%endif

%lang_package

%prep
%autosetup -p1 -n akonadi-calendar-%{version}

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --all-name

%ldconfig_scriptlets -n libKPim6AkonadiCalendar%{kpim6_soversion}
%ldconfig_scriptlets -n libKPim6AkonadiCalendarCore%{kpim6_soversion}

%files
%license LICENSES/*
%{_kf6_debugdir}/akonadi-calendar.categories
%{_kf6_debugdir}/akonadi-calendar.renamecategories

%files -n libKPim6AkonadiCalendarCore%{kpim6_soversion}
%{_kf6_libdir}/libKPim6AkonadiCalendarCore.so.*

%files -n libKPim6AkonadiCalendar%{kpim6_soversion}
%{_kf6_libdir}/libKPim6AkonadiCalendar.so.*

%files -n akonadi-plugin-calendar
%{_kf6_plugindir}/akonadi_serializer_kcalcore.so
%dir %{_kf6_plugindir}/kf6/org.kde.kcalendarcore.calendars
%{_kf6_plugindir}/kf6/org.kde.kcalendarcore.calendars/libakonadicalendarplugin.so
%dir %{_kf6_sharedir}/akonadi
%dir %{_kf6_sharedir}/akonadi/plugins
%dir %{_kf6_sharedir}/akonadi/plugins/serializer
%{_kf6_sharedir}/akonadi/plugins/serializer/akonadi_serializer_kcalcore.desktop

%files -n kalendarac
%{_kf6_bindir}/kalendarac
%{_kf6_configdir}/autostart/org.kde.kalendarac.desktop
%{_kf6_debugdir}/org_kde_kalendarac.categories
%{_kf6_notificationsdir}/kalendarac.notifyrc
%{_kf6_sharedir}/dbus-1/services/org.kde.kalendarac.service

%files devel
%{_includedir}/KPim6/AkonadiCalendar/
%{_kf6_cmakedir}/KPim6AkonadiCalendar/
%{_includedir}/KPim6/AkonadiCalendarCore/
%{_kf6_cmakedir}/KPim6AkonadiCalendarCore/
%{_kf6_libdir}/libKPim6AkonadiCalendar.so
%{_kf6_libdir}/libKPim6AkonadiCalendarCore.so
%if %{with kde_python_bindings}
%dir %{_includedir}/PySide6/
%{_includedir}/PySide6/AkonadiCalendar/
%endif

%if %{with kde_python_bindings}
%files -n python3-akonadi-calendar
%{python_sitearch}/*.so
%{_kf6_sharedir}/PySide6/typesystems/typesystem_akonadi_calendar.xml
%endif

%files lang -f %{name}.lang

%changelog
