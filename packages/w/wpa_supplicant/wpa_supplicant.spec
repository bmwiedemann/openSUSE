#
# spec file for package wpa_supplicant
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


Name:           wpa_supplicant
Version:        2.12.2
Release:        0
Summary:        WPA supplicant implementation
License:        BSD-3-Clause
URL:            https://w1.fi/wpa_supplicant
Source0:        https://w1.fi/releases/%{name}-%{version}.tar.gz
Source1:        https://w1.fi/releases/%{name}-%{version}.tar.gz.asc
Source2:        %{name}.keyring
Source3:        config
Source4:        %{name}.conf
Source5:        fi.w1.wpa_supplicant1.service
Source6:        wpa_supplicant.service
Source7:        wpa_supplicant@.service
# wpa_supplicant-flush-debug-output.patch won't go upstream as it might
# change timings
Patch1:         wpa_supplicant-flush-debug-output.patch
# wpa_supplicant-sigusr1-changes-debuglevel.patch won't go upstream as it
# is not portable
Patch2:         wpa_supplicant-sigusr1-changes-debuglevel.patch
Patch3:         wpa_supplicant-alloc_size.patch
Patch5:         wpa_supplicant-dump-certificate-as-PEM-in-debug-mode.diff
Patch6:         Revert-Mark-authorization-completed-on-driver-indica.patch
# PATCH-FIX-UPSTREAM 559fc8820
Patch8:         D-Bus-Drop-leftover-allow-send_interface-for-root.patch
# PATCH-FIX-UPSTREAM CVE-2026-151535 bsc#1295995
Patch9:         0001-RSN-Verify-EAPOL-Key-frame-length-against-the-MIC-le.patch
# PATCH-FIX-UPSTREAM CVE-2026-151535 bsc#1295995
Patch10:        0002-RSN-Clear-EAPOL-Key-hash-algorithm-when-removing-the.patch
# PATCH-FIX-UPSTREAM bsc#1293237
Patch11:        0001-EAP-FAST-Fix-conf_file_prefix-check-for-PAC-file.patch
# PATCH-FIX-UPSTREAM bsc#1293237
Patch12:        0001-EAP-FAST-Fix-conf_file_prefix-check-build-condition.patch
BuildRequires:  pkgconfig
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(Qt6Core)
BuildRequires:  pkgconfig(Qt6Gui)
BuildRequires:  pkgconfig(Qt6Widgets)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libnl-3.0)
BuildRequires:  pkgconfig(openssl)
Recommends:     wireless-regdb

%description
wpa_supplicant is an implementation of the WPA Supplicant component,
i.e., the part that runs in the client stations. It implements key
negotiation with a WPA Authenticator and it controls the roaming and
IEEE 802.11 authentication/association of the wlan driver.

%package gui
Summary:        WPA supplicant graphical front-end
Requires:       wpa_supplicant

%description gui
This package contains a graphical front-end to wpa_supplicant, an
implementation of the WPA Supplicant component.

%prep
%setup -q -n wpa_supplicant-%{version}
cp %{SOURCE3} wpa_supplicant/.config
%autopatch -p1

%build
cd wpa_supplicant
CFLAGS="%{optflags}" %make_build
CFLAGS="%{optflags}" %make_build eapol_test
cd wpa_gui-qt4
%{qmake6}
%make_build

%install
install -d %{buildroot}/%{_sbindir}
install -m 0755 wpa_supplicant/wpa_cli %{buildroot}%{_sbindir}
install -m 0755 wpa_supplicant/wpa_passphrase %{buildroot}%{_sbindir}
install -m 0755 wpa_supplicant/wpa_supplicant %{buildroot}%{_sbindir}
install -m 0755 wpa_supplicant/eapol_test %{buildroot}%{_sbindir}
install -d %{buildroot}%{_datadir}/dbus-1/system.d
install -m 0644 wpa_supplicant/dbus/dbus-wpa_supplicant.conf %{buildroot}%{_datadir}/dbus-1/system.d/wpa_supplicant.conf
install -d %{buildroot}/%{_sysconfdir}/%{name}
install -m 0600 %{SOURCE4} %{buildroot}/%{_sysconfdir}/%{name}
sed 's-@RUNSTATEDIR@-%{_rundir}-g' -i %{buildroot}/%{_sysconfdir}/%{name}/%{name}.conf
install -d %{buildroot}/%{_datadir}/dbus-1/system-services
install -m 0644 %{SOURCE5} %{buildroot}/%{_datadir}/dbus-1/system-services
install -d %{buildroot}/%{_rundir}/%{name}
install -d %{buildroot}%{_mandir}/man{5,8}
install -m 0644 wpa_supplicant/doc/docbook/*.8 %{buildroot}%{_mandir}/man8
#  wpa_supplicant is built without CONFIG_PRIVSEP
rm %{buildroot}%{_mandir}/man8/wpa_priv.*
install -m 0644 wpa_supplicant/doc/docbook/*.5 %{buildroot}%{_mandir}/man5
install -m 755 wpa_supplicant/wpa_gui-qt4/wpa_gui %{buildroot}%{_sbindir}
install -d %{buildroot}%{_unitdir}
install -m 0644 %{SOURCE6} %{buildroot}%{_unitdir}
install -m 0644 %{SOURCE7} %{buildroot}%{_unitdir}
%if 0%{?suse_version} < 1600
ln -s service %{buildroot}/%{_sbindir}/rcwpa_supplicant
%endif
# avoid spurious dependency on /usr/bin/python
chmod -x wpa_supplicant/examples/*.py

%pre
%service_add_pre wpa_supplicant.service

%post
%service_add_post wpa_supplicant.service

%preun
%service_del_preun wpa_supplicant.service

%postun
%service_del_postun wpa_supplicant.service

%files
%license COPYING
%doc wpa_supplicant/ChangeLog README wpa_supplicant/todo.txt wpa_supplicant/examples wpa_supplicant/wpa_supplicant.conf
%{_sbindir}/eapol_test
%if 0%{?suse_version} < 1600
%{_sbindir}/rcwpa_supplicant
%endif
%{_sbindir}/wpa_cli
%{_sbindir}/wpa_passphrase
%{_sbindir}/wpa_supplicant
%{_datadir}/dbus-1/system.d/%{name}.conf
%{_datadir}/dbus-1/system-services
%config %{_sysconfdir}/%{name}/%{name}.conf
%ghost %dir %{_rundir}/%{name}
%{_unitdir}/wpa_supplicant.service
%{_unitdir}/wpa_supplicant@.service
%dir %{_sysconfdir}/%{name}
%{_mandir}/man8/*
%exclude %{_mandir}/man8/wpa_gui.*
%{_mandir}/man5/*

%files gui
%{_sbindir}/wpa_gui
%{_mandir}/man8/wpa_gui*

%changelog
