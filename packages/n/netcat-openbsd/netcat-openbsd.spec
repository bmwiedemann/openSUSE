#
# spec file for package netcat-openbsd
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


Name:           netcat-openbsd
Version:        1.239
Release:        0
Summary:        TCP/IP swiss army knife
License:        BSD-3-Clause
URL:            https://www.openbsd.org/cgi-bin/cvsweb/src/usr.bin/nc/
Source0:        https://deb.debian.org/debian/pool/main/n/netcat-openbsd/netcat-openbsd_%{version}.orig.tar.gz
# Debian patches from: https://deb.debian.org/debian/pool/main/n/netcat-openbsd/netcat-openbsd_%%{version}-1.debian.tar.xz
# PATCH-FIX-OPENSUSE port-to-linux-with-libbsd.patch -- port to Linux with libbsd from Debian
Patch0:         port-to-linux-with-libbsd.patch
# PATCH-FIX-OPENSUSE build-without-TLS-support.patch -- build without TLS support from Debian
Patch1:         build-without-TLS-support.patch
# PATCH-FIX-OPENSUSE connect-timeout.patch -- fix connect timeout from Debian
Patch2:         connect-timeout.patch
# PATCH-FIX-OPENSUSE get-sev-by-name.patch -- lookup service by name from Debian
Patch3:         get-sev-by-name.patch
# PATCH-FIX-OPENSUSE send-crlf.patch -- flag to translate terminal line feeds to CRLF from Debian
Patch4:         send-crlf.patch
# PATCH-FIX-OPENSUSE quit-timer.patch -- flag to specify a quit timer from Debian
Patch5:         quit-timer.patch
# PATCH-FIX-OPENSUSE udp-scan-timeout.patch -- fix UDP scan timeout from Debian
Patch6:         udp-scan-timeout.patch
# PATCH-FIX-OPENSUSE dccp-support.patch -- DCCP support from Debian
Patch7:         dccp-support.patch
# PATCH-FIX-OPENSUSE broadcast-support.patch -- broadcast support from Debian
Patch8:         broadcast-support.patch
# PATCH-FIX-OPENSUSE serialized-handling-multiple-clients.patch -- serialized handling of multiple clients from Debian
Patch9:         serialized-handling-multiple-clients.patch
# PATCH-FIX-OPENSUSE set-TCP-MD5SIG-correctly-for-client-connections.patch -- fix TCP MD5SIG from Debian
Patch10:        set-TCP-MD5SIG-correctly-for-client-connections.patch
# PATCH-FIX-OPENSUSE destination-port-list.patch -- specify list of destination ports from Debian
Patch11:        destination-port-list.patch
# PATCH-FIX-OPENSUSE use-flags-to-specify-listen-address.patch -- use -s/-p flags to specify listening address from Debian
Patch12:        use-flags-to-specify-listen-address.patch
# PATCH-FIX-OPENSUSE make-getnameinfo-errors-nonfatal-in-report_sock.patch -- nonfatal getnameinfo errors in report_sock from Debian
Patch13:        make-getnameinfo-errors-nonfatal-in-report_sock.patch
# PATCH-FIX-OPENSUSE abstract-unix-domain-socket.patch -- abstract UNIX domain socket support from Debian
Patch14:        abstract-unix-domain-socket.patch
# PATCH-FIX-OPENSUSE misc-failures-and-features.patch -- miscellaneous fixes from Debian
Patch15:        misc-failures-and-features.patch
# SUSE patches
# PATCH-FIX-OPENSUSE port-select-on-connect.patch -- bind address no port support
Patch20:        port-select-on-connect.patch
# PATCH-FIX-OPENSUSE enable-udp-ip_recverr.patch -- enable ICMP errors for UDP
Patch21:        enable-udp-ip_recverr.patch
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libbsd)
Provides:       nc6 = %{version}
Provides:       netcat = %{version}
Obsoletes:      nc6 <= 1.0
Obsoletes:      netcat <= 1.10

%description
A simple Unix utility which reads and writes data across network
connections using TCP or UDP protocol. It is designed to be a reliable
"back-end" tool that can be used directly or easily driven by other
programs and scripts. At the same time it is a feature-rich network
debugging and exploration tool, since it can create almost any kind of
connection you would need and has several interesting built-in
capabilities.

This package contains the OpenBSD rewrite of netcat, including support
for IPv6, proxies, and Unix sockets.

%prep
%autosetup -p1

%build
%make_build \
  CFLAGS="%{optflags} -fvisibility=hidden"

%install
install -D -m0755 nc %{buildroot}%{_bindir}/nc
install -D -m0644 nc.1 %{buildroot}/%{_mandir}/man1/nc.1
ln -s -f %{_bindir}/nc %{buildroot}/%{_bindir}/netcat
ln -s -f nc.1%{ext_man} %{buildroot}/%{_mandir}/man1/netcat.1%{ext_man}

%files
%{_bindir}/nc
%{_bindir}/netcat
%{_mandir}/man1/nc.1%{?ext_man}
%{_mandir}/man1/netcat.1%{?ext_man}

%changelog
