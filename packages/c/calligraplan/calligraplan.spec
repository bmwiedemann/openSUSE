#
# spec file for package calligraplan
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

# Source0 is a repack of the upstream release tarball
#   https://download.kde.org/stable/calligraplan/calligraplan-4.0.1.tar.xz
#   (sha256 9267ea174c04466014343927f73757bb3047dab36a74fc8f38b891e8d8833a39)
# with the prebuilt binary src/convert/jar/planconvert.jar removed.
# A local filename is used because the repacked file no longer matches the
# upstream download.
# spec-cleaner --perl is deliberately not used: on this non-Perl package it
# explodes the single perl BuildRequires into hundreds of perl(...) provider
# dependencies that the build does not need.
%define kf6_version 6.3.0
%define qt6_version 6.5.0
Name:           calligraplan
Version:        4.0.1
Release:        0
Summary:        Project management application
# Legal-Review-Notice: GPL-2.0-only and CC0-1.0 appear only in devtools/release/plan_create_tarball.rb and the CI configuration files; neither is installed or shipped.
License:        GPL-2.0-or-later AND LGPL-2.0-only AND LGPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://calligra.org/
Source0:        calligraplan-%{version}.tar.xz
# PATCH-FIX-OPENSUSE calligraplan-remove-prebuilt-jar.patch i@guoyunhe.me -- do not build the unusable MPXJ filter and do not install the prebuilt planconvert.jar
Patch0:         calligraplan-remove-prebuilt-jar.patch
BuildRequires:  fdupes
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  perl
BuildRequires:  pkgconfig
BuildRequires:  cmake(KChart6) >= 3.0.1
BuildRequires:  cmake(KF6Archive) >= %{kf6_version}
BuildRequires:  cmake(KF6CalendarCore) >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6ConfigWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6DocTools) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Holidays) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6ItemModels) >= %{kf6_version}
BuildRequires:  cmake(KF6ItemViews) >= %{kf6_version}
BuildRequires:  cmake(KF6JobWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6Parts) >= %{kf6_version}
BuildRequires:  cmake(KF6Sonnet) >= %{kf6_version}
BuildRequires:  cmake(KF6TextWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6ThreadWeaver) >= %{kf6_version}
BuildRequires:  cmake(KF6Wallet) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6WindowSystem) >= %{kf6_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KGantt6) >= 3.0.1
BuildRequires:  cmake(PlasmaActivities)
BuildRequires:  cmake(Qca-qt6) >= 2.1.0
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6DBus) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  cmake(Qt6PrintSupport) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  cmake(Qt6Xml) >= %{qt6_version}
BuildRequires:  pkgconfig(shared-mime-info) >= 1.3

%description
Plan is a project management application for managing moderately large
projects with multiple resources. It supports Gantt charts, resource
allocation, cost management, and reporting.

%lang_package

%prep
%autosetup -p1

%build
%cmake_kf6 -DBUILD_TESTING:BOOL=ON

%kf6_build

%install
%kf6_install

rm %{buildroot}%{_kf6_libdir}/*.so

chmod -x %{buildroot}%{_kf6_applicationsdir}/*.desktop

%fdupes %{buildroot}%{_kf6_sharedir}

%find_lang %{name} --all-name --with-html

%check
# The TaskJuggler scheduler tests crash upstream (segfault and abort) and are
# skipped; the remaining tests create a QApplication, so run them headless.
export QT_QPA_PLATFORM=offscreen
ctest --output-on-failure --force-new-ctest-process %{?_smp_mflags} -E "plan-schedulers-tj-(TaskJugglerTester|TJSchedulerTester)"

%ldconfig_scriptlets

%files
%license LICENSES/*
%doc CHANGELOG
%doc %lang(en) %{_kf6_htmldir}/en/calligraplan/
%doc %lang(en) %{_kf6_htmldir}/en/calligraplanportfolio/
%{_kf6_applicationsdir}/org.kde.calligraplan*.desktop
%{_kf6_appstreamdir}/org.kde.calligraplan*.appdata.xml
%{_kf6_bindir}/calligraplan
%{_kf6_bindir}/calligraplanportfolio
%{_kf6_bindir}/calligraplanwork
%{_kf6_configkcfgdir}/calligraplan*.kcfg
%{_kf6_iconsdir}/hicolor/*/apps/calligraplan*
%{_kf6_iconsdir}/hicolor/*/mimetypes/application-x-vnd.kde.*
%{_kf6_kxmlguidir}/calligraplan/
%{_kf6_kxmlguidir}/calligraplanportfolio/
%{_kf6_kxmlguidir}/calligraplanwork/
%{_kf6_libdir}/libcalligraplan*.so.*
%{_kf6_plugindir}/calligraplan/
%{_kf6_sharedir}/calligraplan/
%{_kf6_sharedir}/calligraplanwork/
%{_kf6_sharedir}/mime/packages/calligraplanportfolio_mimetype.xml
%config(noreplace) %{_kf6_sysconfdir}/xdg/calligraplanrc
%config(noreplace) %{_kf6_sysconfdir}/xdg/calligraplanworkrc

%files lang -f %{name}.lang
%exclude %{_kf6_htmldir}/en/

%changelog
