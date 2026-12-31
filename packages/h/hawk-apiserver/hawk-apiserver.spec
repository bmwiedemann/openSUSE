#
# spec file for package hawk-apiserver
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


%define www_base %{_datadir}/hawk

Name:           hawk-apiserver
Version:        1.0.2+git.1798627808.ade4261
Release:        0
Summary:        Web server and API provider for Hawk
License:        GPL-3.0-or-later
Group:          Productivity/Clustering/HA
URL:            https://github.com/ClusterLabs/hawk-apiserver
Source:         %{name}-%{version}.tar.gz
Source2:        %{name}-rpmlintrc
Source3:        vendor.tar.gz
BuildRequires:  gcc
BuildRequires:  golang-packaging
BuildRequires:  libpacemaker-devel >= 1.1.16
BuildRequires:  libqb-devel
BuildRequires:  libxml2-devel
BuildRequires:  make
BuildRequires:  pam-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  golang(API) >= 1.21
Requires:       openssl
Requires:       pacemaker >= 1.1.16
Requires(pre):  permissions
%{?systemd_requires}
BuildRoot:      %{_tmppath}/%{name}-%{version}-build
ExcludeArch:    s390

%{go_nostrip}

%description
This package contains the Hawk API server

%prep
%setup -q
%setup -q -T -D -a 3 # unpack go dependencies in vendor.tar.gz, which was prepared by the source services

%build
%make_build tools CFLAGS="%{optflags}" LIBDIR="%{_libdir}" BINDIR="%{_bindir}" SBINDIR="%{_sbindir}"
go build -mod=vendor \
         -buildmode=pie \
         -ldflags="-s -w -X main.version=%{version}" \
         -o hawk-apiserver

%install
install -D -m 0644 tools/hawk-apiserver.pam %{buildroot}%{_sysconfdir}/pam.d/hawk-apiserver
install -D -m 0755 tools/hawk-apiserver_chkpwd %{buildroot}%{_libexecdir}/hawk-apiserver_chkpwd
install -D -m 0755 tools/generate-ssl-certificate %{buildroot}%{www_base}/bin/generate-ssl-certificate
install -D -m 0755 %{name} "%{buildroot}%{_sbindir}/%{name}"
install -D -m 0644 tools/hawk-apiserver.service %{buildroot}%{_unitdir}/hawk-apiserver.service
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/hawk/tmp

# Web assets
install -d %{buildroot}%{www_base}/static
cp -a static/* %{buildroot}%{www_base}/static/

# Templates
install -d %{buildroot}%{www_base}/templates
cp -a templates/* %{buildroot}%{www_base}/templates/

%pre
%service_add_pre hawk-apiserver.service

%post
%service_add_post hawk-apiserver.service
%set_permissions %{_libexecdir}/hawk-apiserver_chkpwd

%preun
%service_del_preun hawk-apiserver.service

%postun
%service_del_postun hawk-apiserver.service

%verifyscript
%verify_permissions -e %{_libexecdir}/hawk-apiserver_chkpwd

%files
%config(noreplace) %{_sysconfdir}/pam.d/hawk-apiserver
%dir %attr(0750,hacluster,haclient) %{_localstatedir}/lib/hawk
%dir %attr(0750,hacluster,haclient) %{_localstatedir}/lib/hawk/tmp
%verify(not mode) %attr(4750,root,haclient) %{_libexecdir}/hawk-apiserver_chkpwd
%dir %{www_base}/bin
%{www_base}/bin/generate-ssl-certificate
%defattr(-,root,root)
%doc README.md
%license LICENSE
%{_sbindir}/%{name}
%{_unitdir}/hawk-apiserver.service
%dir %{www_base}
%dir %{www_base}/static
%{www_base}/static/*
%dir %{www_base}/templates
%{www_base}/templates/*

%changelog
