#
# spec file for package mddm-config
#
# Copyright (c) 2026 Shawn W Dunn <sfalken@kalpadesktop.org>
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


# The System Settings module for KDE is compiled, so it is a bcond. Without it
# everything is Python, and the whole build is noarch.
#
# No binary package is named after the source, as there is no %%files section for
# it, so that the application can be noarch next to the compiled module. The
# License of the preamble is therefore that of the sources.
%bcond_without kcm

Name:           mddm-config
Version:        0.2.2
Release:        0
Summary:        Configuration tool for the MDDM display manager
License:        GPL-3.0-only AND GPL-3.0-or-later AND GPL-2.0-or-later AND LGPL-2.1-or-later AND CC0-1.0
URL:            https://forge.moderndesktop.dev/ModernDesktopInitiative/mddm-config
Source:         %{url}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

%if %{without kcm}
BuildArch:      noarch
%endif

BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  python3-base
BuildRequires:  scdoc
BuildRequires:  zstd
BuildRequires:  python3-PyQt6
BuildRequires:  python3-commented-configparser
BuildRequires:  python3-pytest

%if %{with kcm}
BuildRequires:  gcc-c++
BuildRequires:  kf6-extra-cmake-modules
BuildRequires:  cmake(KF6Auth)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6KCMUtils)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6Test)
# the QML modules, the style of KDE and kcmshell6, for the tests of the module
BuildRequires:  kf6-kcmutils
BuildRequires:  qt6qmlimport(org.kde.kcmutils)
BuildRequires:  kf6-kirigami
BuildRequires:  qt6qmlimport(org.kde.kirigami)
BuildRequires:  kf6-qqc2-desktop-style
%endif

%description
Configuration tools for the MDDM display manager: a graphical application,
and a System Settings module for KDE Plasma.

%package -n mddm-config-bin
Summary:        Configuration tool for the MDDM display manager
License:        GPL-3.0-or-later AND LGPL-2.1-or-later
Requires:       mddm
Requires:       polkit
Requires:       python3-PyQt6
Requires:       python3-commented-configparser
Provides:       %{name} = %{version}-%{release}
Obsoletes:      %{name} < %{version}-%{release}
BuildArch:      noarch

%description -n mddm-config-bin
A graphical tool to configure the MDDM display manager. It selects the
greeter theme, with previews, and edits the behavior, autologin and
advanced options of MDDM.

Changes are written to a drop-in file,
%{_sysconfdir}/mddm.conf.d/50-mddm-config.conf, by a small privileged
helper that is authorized through polkit, so %{_sysconfdir}/mddm.conf is
never modified.

%package -n kcm-mddm
Summary:        System Settings module for the MDDM login manager
License:        GPL-3.0-only AND GPL-3.0-or-later AND GPL-2.0-or-later AND LGPL-2.1-or-later AND CC0-1.0
# the QML modules that the pages import
Requires:       qt6qmlimport(org.kde.kcmutils)
Requires:       qt6qmlimport(org.kde.kirigami)
Requires:       kf6-kauth
Requires:       mddm
Requires:       polkit
Supplements:    (mddm-conf and systemsettings6)
Provides:       %{name}-kcm = %{version}-%{release}
Obsoletes:      %{name}-kcm < %{version}-%{release}

%description -n kcm-mddm
A System Settings module for KDE Plasma, "Login Screen (MDDM)", modeled on
sddm-kcm. It selects the greeter theme, with previews, and edits the autologin,
user, command and greeter settings of MDDM.

Changes are written to the same drop-in file as mddm-conf writes, by a KAuth
helper that runs as root and is authorized through polkit, so
%{_sysconfdir}/mddm.conf is never modified. It does not need mddm-conf.

%prep
%autosetup -C -p1

%conf
%cmake -DWITH_KCM:STRING=%{?with_kcm:ON}%{!?with_kcm:OFF}

%build
make -C build

%install
%make_install -C build

%check
%ctest

%files -n mddm-config-bin
%license LICENSES
%doc README.md
%{_bindir}/mddm-config
%{_libexecdir}/mddm-config-service
%{_datadir}/applications/mddm-config.desktop
%{_datadir}/mddm-config/
%{_datadir}/polkit-1/actions/org.moderndesktop.mddm-config.policy
%{_datadir}/dbus-1/system-services/org.moderndesktop.MddmConfig1.service
%{_datadir}/dbus-1/system.d/org.moderndesktop.MddmConfig1.conf
%{_mandir}/man1/mddm-config.1%{?ext_man}
%{_mandir}/man8/mddm-config-service.8%{?ext_man}

%if %{with kcm}
%files -n kcm-mddm
%license LICENSES
%{_kf6_pluginsdir}/plasma/kcms/systemsettings/kcm_mddm.so
%{_kf6_libexecdir}/kauth/kcmmddm_authhelper
%{_kf6_applicationsdir}/kcm_mddm.desktop
%{_kf6_sharedir}/dbus-1/system-services/org.kde.kcontrol.kcmmddm.service
%{_kf6_dbuspolicydir}/org.kde.kcontrol.kcmmddm.conf
%{_datadir}/polkit-1/actions/org.kde.kcontrol.kcmmddm.policy
%endif

%changelog
