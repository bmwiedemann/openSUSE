#
# spec file for package mddm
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


Name:           mddm
Version:        0.50.0
Release:        0
Summary:        Modern Desktop Display Manager
License:        GPL-2.0-or-later AND CC-BY-SA-3.0 AND CC-BY-3.0 AND MIT
URL:            https://forge.moderndesktop.dev/ModernDesktopInitiative/mddm
Source:         %{url}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz

# PATCH-FIX-UPSTREAM mddm-login-defs-runtime.patch sfalken@kalpadesktop.org
Patch0:         mddm-login-defs-runtime.patch


BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  pam-devel
BuildRequires:  pkgconfig
BuildRequires:  python3-docutils
BuildRequires:  sysuser-tools
BuildRequires:  zstd

BuildRequires:  cmake(PolkitQt6-1)
BuildRequires:  cmake(Qt6Core) >= 6.5.0
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickTest)
BuildRequires:  cmake(Qt6Test)

BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(systemd)
# X11 sessions: the helper writes Xauthority cookies with libXau
BuildRequires:  pkgconfig(xau)
# The greeter reads the keyboard state
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xkbcommon)
%{?systemd_ordering}
%sysusers_requires

# The greeter runs on a Wayland compositor, the default CompositorCommand is
# "weston --shell=kiosk"
Requires:       weston
# The QML components are not installed in the Qt qml directory, so the
# dependency generator does not provide them, but the bundled themes import them
Provides:       qt6qmlimport(MddmComponents.2) = 0

%description
MDDM is a display manager for Wayland, a fork of SDDM. It uses technologies
like QtQuick, which gives the designer the ability to create animated user
interfaces. X11 desktop sessions can still be started.

%prep
%autosetup -C -p1

%conf
%cmake \
      -DBUILD_MAN_PAGES=ON \
      -DENABLE_UTMP=OFF \
      -DSTATE_DIR="%{_localstatedir}/lib/mddm" \
      -DDBUS_CONFIG_DIR=%{_datadir}/dbus-1/system.d \
      -DPAM_CONFIG_DIR="%{_pam_vendordir}" \
      -DPAM_OS_CONFIGURATION=suse

%build
make -C build

%install
%make_install -C build

install -d %{buildroot}%{_localstatedir}/lib/mddm
install -d %{buildroot}%{_sysconfdir}/mddm.conf.d
install -d %{buildroot}%{_prefix}/lib/mddm/mddm.conf.d

%sysusers_generate_pre %{buildroot}%{_sysusersdir}/mddm.conf mddm mddm.conf

%fdupes %{buildroot}%{_datadir}/mddm

%check
%ctest

%pre -f mddm.pre
%service_add_pre mddm.service

%post
%service_add_post mddm.service
%tmpfiles_create %{_tmpfilesdir}/mddm.conf

%preun
%service_del_preun mddm.service

%postun
%service_del_postun_without_restart mddm.service

%files
%license LICENSE*
%doc README*
%dir %{_sysconfdir}/mddm.conf.d/
%{_pam_vendordir}/mddm
%{_pam_vendordir}/mddm-autologin
%{_pam_vendordir}/mddm-greeter
%{_datadir}/dbus-1/system.d/org.freedesktop.DisplayManager-mddm.conf
%{_datadir}/polkit-1/actions/org.moderndesktop.mddm.policy
%{_bindir}/mddm
%{_bindir}/mddm-greeter-qt6
%dir %{_datadir}/mddm/
%dir %{_prefix}/lib/mddm/
%dir %{_prefix}/lib/mddm/mddm.conf.d/
%{_libexecdir}/mddm-helper
%{_libexecdir}/mddm-helper-start-wayland
%{_libexecdir}/mddm-helper-start-x11user
%{_datadir}/mddm/faces/
%{_datadir}/mddm/flags/
%{_datadir}/mddm/qml/
%{_datadir}/mddm/scripts/
%{_datadir}/mddm/themes/
%{_datadir}/mddm/translations-qt6/
%ghost %attr(750,mddm,mddm) %dir %{_localstatedir}/lib/mddm
%{_mandir}/man*/mddm*%{ext_man}
%{_unitdir}/mddm.service
%{_sysusersdir}/mddm.conf
%{_tmpfilesdir}/mddm.conf

%changelog
