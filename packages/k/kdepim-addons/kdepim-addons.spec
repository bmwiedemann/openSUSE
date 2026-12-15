#
# spec file for package kdepim-addons
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Andreas Stieger <Andreas.Stieger@gmx.de>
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
%define ktextaddons_version 2.2.0
#
%bcond_without released
Name:           kdepim-addons
Version:        26.12.0
Release:        0
Summary:        Addons for KDE PIM applications
License:        GPL-2.0-only
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
Source3:        vendor.tar.zst
# PATCH-FIX-OPENSUSE
Patch0:         0001-Enable-the-expert-plugin-by-default.patch
BuildRequires:  fdupes
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  libmarkdown-devel
BuildRequires:  zstd
BuildRequires:  cmake(Corrosion)
BuildRequires:  cmake(Gpgmepp)
BuildRequires:  cmake(KF6CalendarCore) >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6Contacts) >= %{kf6_version}
BuildRequires:  cmake(KF6Crash) >= %{kf6_version}
BuildRequires:  cmake(KF6DBusAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Declarative) >= %{kf6_version}
BuildRequires:  cmake(KF6GuiAddons) >= %{kf6_version}
BuildRequires:  cmake(KF6Holidays) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6IconThemes) >= %{kf6_version}
BuildRequires:  cmake(KF6KCMUtils) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6Mime) >= %{kf6_version}
BuildRequires:  cmake(KF6Notifications) >= %{kf6_version}
BuildRequires:  cmake(KF6Parts) >= %{kf6_version}
BuildRequires:  cmake(KF6Prison) >= %{kf6_version}
BuildRequires:  cmake(KF6SyntaxHighlighting) >= %{kf6_version}
BuildRequires:  cmake(KF6TextAddonsWidgets) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextCustomEditor) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextGrammarCheck) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextTemplate) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextTranslator) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6TextUtils) >= %{ktextaddons_version}
BuildRequires:  cmake(KF6XmlGui) >= %{kf6_version}
BuildRequires:  cmake(KPim6AddressbookImportExport) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Akonadi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6AkonadiCalendar) >= %{kpim6_version}
BuildRequires:  cmake(KPim6AkonadiContactWidgets) >= %{kpim6_version}
BuildRequires:  cmake(KPim6CalendarSupport) >= %{kpim6_version}
BuildRequires:  cmake(KPim6EventViews) >= %{kpim6_version}
BuildRequires:  cmake(KPim6GrantleeTheme) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Gravatar) >= %{kpim6_version}
BuildRequires:  cmake(KPim6IMAP) >= %{kpim6_version}
BuildRequires:  cmake(KPim6IdentityManagementCore) >= %{kpim6_version}
BuildRequires:  cmake(KPim6ImportWizard) >= %{kpim6_version}
BuildRequires:  cmake(KPim6IncidenceEditor) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Itinerary) >= %{kpim6_version}
BuildRequires:  cmake(KPim6KSieveUi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6LdapWidgets) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Libkdepim) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Libkleo) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MailCommon) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MailImporterAkonadi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MailTransport) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MessageComposer) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MessageCore) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MessageList) >= %{kpim6_version}
BuildRequires:  cmake(KPim6MessageViewer) >= %{kpim6_version}
BuildRequires:  cmake(KPim6PimCommonAkonadi) >= %{kpim6_version}
BuildRequires:  cmake(KPim6PkPass) >= %{kpim6_version}
BuildRequires:  cmake(KPim6TemplateParser) >= %{kpim6_version}
BuildRequires:  cmake(KPim6TextEdit) >= %{kpim6_version}
BuildRequires:  cmake(KPim6Tnef) >= %{kpim6_version}
BuildRequires:  cmake(KPim6WebEngineViewer) >= %{kpim6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6WebEngineWidgets) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
# It can only build on the same platforms as Qt Webengine
ExclusiveArch:  x86_64 %{x86_64} aarch64 riscv64

%description
Addons for KDE PIM applications, such as extensions for KMail, additional
themes, and plugins providing extra or advanced functionality.

%package imports
Summary:        QtQuick plugins for KDE PIM addons

%description imports
Addons for KDE PIM applications, such as extensions for KMail, additional
themes, and plugins providing extra or advanced functionality. This package
provides QtQuick plugins to use these addons in applications written in QML.

%lang_package

%prep
%autosetup -p1 -a3

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --all-name

%ldconfig_scriptlets

%files
%license LICENSES/*
%{_kf6_bindir}/kmail_antivir.sh
%{_kf6_bindir}/kmail_clamav.sh
%{_kf6_bindir}/kmail_fprot.sh
%{_kf6_bindir}/kmail_sav.sh
%{_kf6_configdir}/kmail.antispamrc
%{_kf6_configdir}/kmail.antivirusrc
%{_kf6_configkcfgdir}/webengineurlinterceptoradblock.kcfg
%{_kf6_debugdir}/kdepim-addons.categories
%{_kf6_debugdir}/kdepim-addons.renamecategories
%{_kf6_libdir}/libadblockplugin.so.*
%{_kf6_libdir}/libakonadidatasetools.so.*
%{_kf6_libdir}/libdkimverifyconfigure.so.*
%{_kf6_libdir}/libexpireaccounttrashfolderconfig.so.*
%{_kf6_libdir}/libfolderconfiguresettings.so.*
%{_kf6_libdir}/libkaddressbookmergelibprivate.so.*
%{_kf6_libdir}/libkmailconfirmbeforedeleting.so.*
%{_kf6_libdir}/libkmailmarkdown.so.*
%{_kf6_libdir}/libkmailquicktextpluginprivate.so.*
%{_kf6_libdir}/libKPim6AutoGenerateText.so.*
%{_kf6_libdir}/libopenurlwithconfigure.so.*
%{_kf6_libdir}/libshorturlpluginprivate.so.*
%dir %{_kf6_plugindir}/autogeneratetext
%dir %{_kf6_plugindir}/autogeneratetext/toolplugins
%{_kf6_plugindir}/autogeneratetext/toolplugins/kaichat_addressbookplugin.so
%{_kf6_plugindir}/autogeneratetext/toolplugins/kaichat_calendarplugin.so
%{_kf6_plugindir}/pim6/akonadi/
%{_kf6_plugindir}/pim6/contacteditor/
%{_kf6_plugindir}/pim6/importwizard/
%{_kf6_plugindir}/pim6/kaddressbook/
%dir %{_kf6_plugindir}/pim6
%dir %{_kf6_plugindir}/pim6/kcms
%{_kf6_plugindir}/pim6/kcms/kleopatra/
%{_kf6_plugindir}/pim6/kmail/
%{_kf6_plugindir}/pim6/ldapactivities/
%{_kf6_plugindir}/pim6/libksieve/
%{_kf6_plugindir}/pim6/mailtransport/
%{_kf6_plugindir}/pim6/mailtransportactivities/
%{_kf6_plugindir}/pim6/messageviewer/
%{_kf6_plugindir}/pim6/pimcommon
%{_kf6_plugindir}/pim6/templateparser/
%{_kf6_plugindir}/pim6/webengineviewer/
%{_kf6_plugindir}/plasmacalendarplugins/
%if %{pkg_vcmp cmake(KF6TextUtils) >= 2.2.81}
%{_kf6_bindir}/akonadimcpprotocol
%{_kf6_configdir}/autostart/org.kde.akonadimcpprotocol.desktop
%{_kf6_notificationsdir}/akonadimcpprotocol.notifyrc
%{_kf6_plugindir}/pim6/kcms/akonadimcpserver/
%endif

%files imports
%{_kf6_qmldir}/org/kde/CalendarEventsPlugin

%files lang -f %{name}.lang

%changelog
