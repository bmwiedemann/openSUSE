#
# spec file for package hostapd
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


%bcond_without  apparmor
Name:           hostapd
Version:        2.12.2
Release:        0
Summary:        Daemon for running a WPA capable Access Point
License:        BSD-3-Clause OR GPL-2.0-only
URL:            https://w1.fi/
Source:         https://w1.fi/releases/hostapd-%{version}.tar.gz
Source1:        https://w1.fi/releases/hostapd-%{version}.tar.gz.asc
# https://keyserver.ubuntu.com/pks/lookup?op=get&search=0x2B6EF432EFC895FA#/%%{name}.keyring
Source2:        %{name}.keyring
Source3:        config
Source4:        hostapd.service
Source5:        apparmor-usr.sbin.hostapd
# PATCH-FIX-UPSTREAM CVE-2026-151535 bsc#1295995
Patch0:         0001-RSN-Verify-EAPOL-Key-frame-length-against-the-MIC-le.patch
# PATCH-FIX-UPSTREAM CVE-2026-151535 bsc#1295995
Patch1:         0002-RSN-Clear-EAPOL-Key-hash-algorithm-when-removing-the.patch
BuildRequires:  openssl-devel
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libnl-3.0) >= 3.0
BuildRequires:  pkgconfig(libnl-genl-3.0)
BuildRequires:  pkgconfig(libnl-route-3.0)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(systemd)
%{?systemd_requires}
%if %{with apparmor}
BuildRequires:  apparmor-abstractions
BuildRequires:  apparmor-rpm-macros
Recommends:     apparmor-abstractions
%endif

%description
hostapd is a user space daemon for access point and authentication
servers. It implements IEEE 802.11 access point management, IEEE
802.1X/WPA/WPA2/EAP Authenticators, RADIUS client, EAP server, and
RADIUS authentication server. Currently, hostapd supports HostAP,
madwifi, and prism54 drivers. It also supports wired IEEE 802.1X
authentication via any ethernet driver.

%prep
%setup -q
cp %{SOURCE3} hostapd/.config
%autopatch -p1

%build
cd hostapd
CFLAGS="%{optflags}" make  %{?_smp_mflags} V=1

%install
cd hostapd
install -d %{buildroot}/%{_sbindir}
install -d %{buildroot}%{_sysconfdir}
install -d %{buildroot}/%{_mandir}/man8
install -m 755 hostapd %{buildroot}/%{_sbindir}
ln -s %{_sbindir}/service %{buildroot}/%{_sbindir}/rchostapd
install -m 755 hostapd_cli %{buildroot}/%{_sbindir}
install -m 600 hostapd.conf %{buildroot}%{_sysconfdir}
install -m 644 hostapd.accept %{buildroot}%{_sysconfdir}
install -m 644 hostapd.deny %{buildroot}%{_sysconfdir}
install -m 600 hostapd.eap_user %{buildroot}%{_sysconfdir}
install -m 600 hostapd.radius_clients %{buildroot}%{_sysconfdir}
install -m 644 hostapd.sim_db %{buildroot}%{_sysconfdir}
install -m 644 hostapd.vlan %{buildroot}%{_sysconfdir}
install -m 600 hostapd.wpa_psk %{buildroot}%{_sysconfdir}
install -m 644 hostapd.8 %{buildroot}/%{_mandir}/man8
install -D -m 0644 %{SOURCE4} %{buildroot}%{_unitdir}/hostapd.service
%if %{with apparmor}
# AppArmor profile
mkdir -p %{buildroot}%{apparmor_profilesdir}
install -m 0644 %{SOURCE5} %{buildroot}%{apparmor_profilesdir}/usr.sbin.hostapd
%endif

%pre
%service_add_pre hostapd.service

%post
%service_add_post hostapd.service
%if %{with apparmor}
%apparmor_reload %{apparmor_profilesdir}/usr.sbin.hostapd
%endif

%preun
%service_del_preun hostapd.service

%postun
%service_del_postun hostapd.service

%files
%config(noreplace) %{_sysconfdir}/hostapd.*
%if %{with apparmor}
%dir %{apparmor_profilesdir}
%config %{apparmor_profilesdir}/usr.sbin.hostapd
%endif
%{_sbindir}/*
%license COPYING
%doc hostapd/ChangeLog hostapd/README hostapd/wired.conf hostapd/hostapd.conf
%{_mandir}/man8/*
%{_unitdir}/hostapd.service

%changelog
