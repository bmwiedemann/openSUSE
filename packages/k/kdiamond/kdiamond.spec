#
# spec file for package kdiamond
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

%bcond_without released
Name:           kdiamond
Version:        26.12.0
Release:        0
Summary:        Single player puzzle game
License:        GPL-2.0-or-later
URL:            https://apps.kde.org/kdiamond
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KDEGames6)
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6ConfigWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DocTools) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6NotifyConfig) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
Obsoletes:      kdiamond5 < %{version}
Provides:       kdiamond5 = %{version}

%description
The objective of the game is to build lines of three similar diamonds.

%lang_package

%prep
%autosetup -p1

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --with-man --with-html --all-name

%files
%license LICENSES/*
%doc %lang(en) %{_kf6_htmldir}/en/kdiamond/
%{_kf6_applicationsdir}/org.kde.kdiamond.desktop
%{_kf6_appstreamdir}/org.kde.kdiamond.appdata.xml
%{_kf6_bindir}/kdiamond
%{_kf6_configkcfgdir}/kdiamond.kcfg
%{_kf6_iconsdir}/hicolor/*/apps/kdiamond.*
%{_kf6_knsrcfilesdir}/kdiamond.knsrc
%{_kf6_notificationsdir}/kdiamond.notifyrc
%{_kf6_sharedir}/kdiamond/
%{_kf6_sharedir}/sounds/KDiamond-*

%files lang -f %{name}.lang
%exclude %{_kf6_htmldir}/en/kdiamond/

%changelog
