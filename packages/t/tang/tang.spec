#
# spec file for package tang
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


Name:           tang
Version:        16
Release:        0
Summary:        Server for binding data to network presence
License:        GPL-3.0-or-later
URL:            https://github.com/latchset/tang
Source0:        https://github.com/latchset/tang/releases/download/v%{version}/%{name}-%{version}.tar.xz
Source1:        tang.sysusers
Source2:        tang.tmpfiles
# PATCH-FIX-OPENSUSE tang-var-lib.patch -- keep the key database in /var/lib/tang instead of /var/db/tang (FHS)
Patch0:         tang-var-lib.patch
BuildRequires:  asciidoc
BuildRequires:  libjose-devel >= 8
# Leap 16.0 has no llhttp; tang falls back to http-parser (meson.build)
%if 0%{?suse_version} > 1600
BuildRequires:  llhttp-devel
%else
BuildRequires:  http-parser-devel
%endif
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  sysuser-tools
BuildRequires:  pkgconfig(systemd)
# needed by the test suite
BuildRequires:  curl
BuildRequires:  iproute2
BuildRequires:  jose >= 8
BuildRequires:  socat
# tangd-keygen, tangd-rotate-keys and tang-show-keys call the jose tool
Requires:       jose >= 8
# tang-show-keys fetches the advertisement via curl
Requires:       curl
%if 0%{?suse_version} > 1600
# /var/lib/tang is labelled tangd_var_lib_t from this policy on (bsc#1291210)
Requires:       (selinux-policy-targeted >= 20261215 if selinux-policy-targeted)
%endif
%sysusers_requires
%{?systemd_ordering}

%description
Tang is a server for binding data to network presence. A client
(usually Clevis) can encrypt data, for example a LUKS key, so that it
can only be recovered while the Tang server is reachable. Tang stores
no client data; it only advertises its public keys and performs the
key exchange of the McCallum-Relyea protocol.

The server is socket-activated and listens on port 80 by default.

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install
install -D -m 0644 %{SOURCE1} %{buildroot}%{_sysusersdir}/tang.conf
install -D -m 0644 %{SOURCE2} %{buildroot}%{_tmpfilesdir}/tang.conf
install -d -m 0700 %{buildroot}%{_localstatedir}/lib/tang
%sysusers_generate_pre %{SOURCE1} tang tang.conf

%check
%meson_test

%pre -f tang.pre
%service_add_pre tangd.socket

%post
%tmpfiles_create %{_tmpfilesdir}/tang.conf
%service_add_post tangd.socket

%preun
%service_del_preun tangd.socket

%postun
%service_del_postun tangd.socket

%files
%license COPYING
%doc README.md
%{_bindir}/tang-show-keys
%{_libexecdir}/tangd
%{_libexecdir}/tangd-keygen
%{_libexecdir}/tangd-rotate-keys
%{_unitdir}/tangd.socket
%{_unitdir}/tangd@.service
%{_sysusersdir}/tang.conf
%{_tmpfilesdir}/tang.conf
%{_mandir}/man1/tang-show-keys.1%{?ext_man}
%{_mandir}/man1/tangd-rotate-keys.1%{?ext_man}
%{_mandir}/man8/tang.8%{?ext_man}
%ghost %dir %attr(0700,tang,tang) %{_localstatedir}/lib/tang

%changelog
