#
# spec file for package calendarsupport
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
Name:           calendarsupport
Version:        26.12.0
Release:        0
Summary:        KDE PIM calendaring support library
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6CalendarCore) >= %{kf6_version}
BuildRequires:  cmake(KF6Codecs) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Holidays) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Mime) >= %{kf6_version}
BuildRequires:  cmake(KF6TextCustomEditor) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextTemplate) >= %{kf6_version}
BuildRequires:  cmake(KPim6Akonadi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6AkonadiCalendar) >= %{kpim6_version}
BuildRequires:  cmake(KPim6GrantleeTheme) >= %{kpim6_version}
BuildRequires:  cmake(KPim6IdentityManagementCore) >= %{kpim6_version}
BuildRequires:  cmake(Qt6PrintSupport) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
Obsoletes:      libKPim6CalendarSupport6-lang
# It can only build on the same platforms as Qt Webengine
ExclusiveArch:  x86_64 %{x86_64} aarch64 riscv64

%description
This package contains the calendarsupport library, used by KDE PIM applications
to handle calendaring.

%package -n libKPim6CalendarSupport%{kpim6_soversion}
Summary:        Library for handling calendaring in PIM applications
Requires:       calendarsupport >= %{version}
Obsoletes:      libKF5CalendarSupport5 < %{version}
Obsoletes:      libKPim5CalendarSupport5 < %{version}
Obsoletes:      libKPim5CalendarSupport5-lang < %{version}

%description -n libKPim6CalendarSupport%{kpim6_soversion}
This package contains the calendarsupport library, used by KDE PIM applications
to handle calendaring.

%package devel
Summary:        Development package for the KDEPIM Calendarsupport library
Requires:       libKPim6CalendarSupport%{kpim6_soversion} = %{version}
Requires:       cmake(KF6Mime) >= %{kf6_version}
Requires:       cmake(KPim6AkonadiCalendar) >= %{kpim6_version}
Requires:       cmake(KPim6IdentityManagementCore) >= %{kpim6_version}
Requires:       cmake(Qt6PrintSupport) >= %{qt6_version}

%description devel
The development package for the calendarsupport libraries

%lang_package

%prep
%autosetup -p1

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --all-name

%ldconfig_scriptlets -n libKPim6CalendarSupport%{kpim6_soversion}

%files
%{_kf6_debugdir}/calendarsupport.categories
%{_kf6_debugdir}/calendarsupport.renamecategories

%files -n libKPim6CalendarSupport%{kpim6_soversion}
%license LICENSES/*
%{_libdir}/libKPim6CalendarSupport.so.*

%files devel
%{_includedir}/KPim6/CalendarSupport/
%{_kf6_cmakedir}/KPim6CalendarSupport/
%{_kf6_libdir}/libKPim6CalendarSupport.so

%files lang -f %{name}.lang

%changelog
