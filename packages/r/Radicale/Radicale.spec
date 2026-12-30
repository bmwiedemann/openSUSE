#
# spec file for package Radicale
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2012-2026 Ákos Szőts <akos@szots.dev>
# Copyright (c) 2011 Marcus Rueckert <darix@opensu.se>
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


%define pkg_name       radicale
%define pkg_config     %{_sysconfdir}/%{pkg_name}
%define pkg_home       %{_localstatedir}/lib/%{pkg_name}
%define pkg_user_group %{pkg_name}
%define pk_min_ver 1.1.0
%define pt_min_ver 7
%define st_min_ver 61.2
%define py_min_ver 3.9
%define vo_min_ver 0.9.8
%define vo_max_ver 1.0.0
Name:           Radicale
Version:        3.9.4
Release:        0
Summary:        A CalDAV calendar and CardDav contact server
License:        GPL-3.0-or-later
Group:          Productivity/Office/Other
URL:            https://www.radicale.org/
Source:         https://github.com/Kozea/Radicale/archive/v%{version}.tar.gz#/Radicale-%{version}.tar.gz
Source1:        radicale.service
Source2:        system-user-%{pkg_user_group}.conf
Source3:        radicale.firewalld
Source4:        %{name}.rpmlintrc
BuildRequires:  fdupes
BuildRequires:  firewall-macros
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  python3-argon2-cffi
BuildRequires:  python3-bcrypt
BuildRequires:  python3-defusedxml
BuildRequires:  python3-ldap3
BuildRequires:  python3-passlib
BuildRequires:  python3-pika >= %{pk_min_ver}
BuildRequires:  python3-pytest >= %{pt_min_ver}
BuildRequires:  python3-pytest-cov
BuildRequires:  python3-python-pam
BuildRequires:  python3-requests
BuildRequires:  python3-setuptools >= %{st_min_ver}
BuildRequires:  python3-vobject < %{vo_max_ver}
BuildRequires:  python3-vobject >= %{vo_min_ver}
BuildRequires:  python3-waitress
BuildRequires:  systemd-rpm-macros
BuildRequires:  sysuser-tools
BuildRequires:  pkgconfig(python3) >= %{py_min_ver}
Requires:       python3 >= %{py_min_ver}
Requires:       python3-defusedxml
Requires:       python3-passlib
Requires:       python3-vobject < %{vo_max_ver}
Requires:       python3-vobject >= %{vo_min_ver}
Recommends:     apache2-utils
Recommends:     python3-argon2-cffi
Recommends:     python3-bcrypt
Recommends:     python3-ldap3
Recommends:     python3-pika >= %{pk_min_ver}
Recommends:     python3-python-pam
Recommends:     python3-requests
BuildArch:      noarch
%sysusers_requires
%if 0%{?suse_version} <= 1610
# python3-python-pam <= 2.1.0: https://github.com/FirefighterBlu3/python-pam/issues/41
BuildRequires:  python3-six
Recommends:     python3-six
%endif

%description
Radicale is a server for CalDAV (calendars, to-do lists) and CardDAV (contacts).

* Shares calendars and contact lists through CalDAV, CardDAV and HTTP.
* Supports events, todos, journal entries and business cards.
* Works out-of-the-box, no setup or configuration required.
* Can limit access by authentication.
* Can secure connections with TLS.
* Works with many CalDAV and CardDAV clients.
* Stores all data on the file system in a directory structure.
* Can be extended with plugins.

%prep
%autosetup
mv setup.py.legacy setup.py

# Restore "passlib" requirement until libpass files for PEP 541
# https://github.com/Kozea/Radicale/issues/1980
sed -i 's|libpass[^"]*|passlib|' pyproject.toml

%build
%python3_build
%sysusers_generate_pre %{SOURCE2} %{pkg_user_group} system-user-%{pkg_user_group}.conf

%install
%python3_install
install -m 0750 -d %{buildroot}%{pkg_config}/ %{buildroot}%{pkg_home}/
install -m 0640 config %{buildroot}%{pkg_config}/config
install -m 0640 rights %{buildroot}%{pkg_config}/rights
install -m 0755 -d %{buildroot}%{_sbindir}/
install -D -m 444 %{SOURCE1} %{buildroot}%{_unitdir}/%{pkg_name}.service
install -D -m 644 %{SOURCE3} %{buildroot}%{_prefix}/lib/firewalld/services/%{pkg_name}.xml

ln -sfv %{_sbindir}/service %{buildroot}%{_sbindir}/rc%{pkg_name}

mkdir %{buildroot}%{pkg_home}/collections
%fdupes %{buildroot}%{python3_sitelib}

mkdir -p %{buildroot}%{_sysusersdir}
install -m 0644 %{SOURCE2} %{buildroot}%{_sysusersdir}/

%check
pytest

%pre -f %{pkg_user_group}.pre
%service_add_pre %{pkg_name}.service

%post
test -e %{pkg_config}/users  || touch %{pkg_config}/users
%service_add_post %{pkg_name}.service
%firewalld_reload

%preun
%service_del_preun %{pkg_name}.service

%postun
%service_del_postun %{pkg_name}.service
%firewalld_reload

%files
%license COPYING.md
%doc CHANGELOG.md DOCUMENTATION.md README.md
%{_bindir}/%{pkg_name}
%{python3_sitelib}/%{name}-%{version}-py*.egg-info
%{python3_sitelib}/%{pkg_name}/
%{_sbindir}/rc%{pkg_name}
%{_unitdir}/%{pkg_name}.service
%config(noreplace) %attr(-,root,%{pkg_user_group}) %{pkg_config}/
%dir %attr(-,%{pkg_user_group},%{pkg_user_group}) %{pkg_home}/
%dir %attr(-,%{pkg_user_group},%{pkg_user_group}) %{pkg_home}/collections

# Register users config file (no "users" example, contrary to "rights")
%ghost %config(noreplace) %attr(660,%{pkg_user_group},%{pkg_user_group}) %{pkg_config}/users

# User/group creation with sysusers.d(5)
%{_sysusersdir}/system-user-%{pkg_user_group}.conf

# Firewalld config
%dir %{_prefix}/lib/firewalld
%dir %{_prefix}/lib/firewalld/services
%{_prefix}/lib/firewalld/services/%{pkg_name}.xml

%changelog
