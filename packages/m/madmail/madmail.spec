#
# spec file for package madmail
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

Name:           madmail
Version:        2.42.0
Release:        0
Summary:        Single-binary chatmail relay server
License:        AGPL-3.0-or-later
URL:            https://github.com/themadorg/madmail
Source0:        https://codeload.github.com/themadorg/madmail/tar.gz/refs/tags/v%{version}#/madmail-%{version}.tar.gz
Source1:        vendor.tar.zst
Source2:        madmail.service
Source3:        madmail.sysusers
Source4:        madmail.tmpfiles
BuildRequires:  cargo-packaging
BuildRequires:  rust >= 1.75
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  sysuser-tools
BuildRequires:  systemd-rpm-macros
%sysusers_requires
%{?systemd_ordering}

%description
Madmail is a chatmail relay implemented as a single binary. It provides
SMTP, IMAP and HTTP services with automatic account creation, suitable for
Delta Chat clients. It can be run without DNS records using IP addresses
and self-signed TLS certificates, e.g. for local testing.

This build does not include the admin web UI nor the embedded iroh relay.

%prep
%autosetup -a1 -n madmail-%{version}
# upstream config forces cross-compilation linkers that don't exist on native builds
sed -i '/^linker = /d' .cargo/config.toml

%build
export OPENSSL_NO_VENDOR=1
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
%{cargo_build} --package chatmail
%sysusers_generate_pre %{SOURCE3} %{name} %{name}.conf

%install
install -D -m 0755 target/release/madmail %{buildroot}%{_bindir}/madmail
install -D -m 0644 chatmail.toml.example %{buildroot}%{_docdir}/%{name}/chatmail.toml.example
install -D -m 0644 %{SOURCE2} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 0644 %{SOURCE3} %{buildroot}%{_sysusersdir}/%{name}.conf
install -D -m 0644 %{SOURCE4} %{buildroot}%{_tmpfilesdir}/%{name}.conf
install -d -m 0750 %{buildroot}%{_sysconfdir}/%{name}

%pre -f %{name}.pre
%service_add_pre %{name}.service

%post
%tmpfiles_create %{_tmpfilesdir}/%{name}.conf
%service_add_post %{name}.service

%preun
%service_del_preun %{name}.service

%postun
%service_del_postun %{name}.service

%files
%license LICENCE
%doc README.md CHANGELOG.md
%{_docdir}/%{name}/chatmail.toml.example
%{_bindir}/madmail
%{_unitdir}/%{name}.service
%{_sysusersdir}/%{name}.conf
%{_tmpfilesdir}/%{name}.conf
%dir %attr(0750,%{name},%{name}) %{_sysconfdir}/%{name}
%ghost %dir %{_sharedstatedir}/%{name}

%changelog
