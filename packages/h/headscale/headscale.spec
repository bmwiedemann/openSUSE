#
# spec file for package headscale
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


%define alpha_version 0.30.0~alpha.1
%define alpha_dir headscale-%{alpha_version}

Name:           headscale
Version:        0.29.8
Release:        0
Summary:        An open source, self-hosted implementation of the Tailscale control server
License:        BSD-3-Clause
URL:            https://headscale.net
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
Source2:        headscale.sysusers
Source3:        headscale.tmpfs.conf
Source4:        headscale.systemd.service
Source5:        config-example.yaml
Source6:        derp-example.yaml
Source10:       %{alpha_dir}.tar.zst
Source11:       vendor-0.30.tar.zst
Source12:       README-0.30.md
BuildRequires:  go >= 1.27.3
BuildRequires:  sysuser-shadow
BuildRequires:  sysuser-tools
BuildRequires:  zstd
BuildRequires:  pkgconfig(systemd)
Suggests:       postgresql-server
Suggests:       wireguard-tools
%{?systemd_ordering}
%{?sysusers_requires}

%description
Headscale aims to implement a self-hosted, open source alternative to the
Tailscale control server. Headscale's goal is to provide self-hosters and
hobbyists with an open-source server they can use for their projects and labs.
It implements a narrow scope, a single Tailnet, suitable for a personal use, or
a small open-source organisation.

%prep
%autosetup -a1 -p1

tar xf %{SOURCE10}
pushd %{alpha_dir}
tar xf %{SOURCE11}
popd
cp %{SOURCE12} .

%build
# currently setting the version and commit hash via ldflags does
# not look functional. So we patch the values in via perl for now.

DATE_FMT="+%%Y-%%m-%%dT%%H:%%M:%%SZ"
BUILD_DATE=$(date -u -d "@${SOURCE_DATE_EPOCH}" "${DATE_FMT}" 2>/dev/null || date -u -r "${SOURCE_DATE_EPOCH}" "${DATE_FMT}" 2>/dev/null || date -u "${DATE_FMT}")

version_file="hscontrol/types/version.go"

perl -p -i.bak -e "s|(Version:\s+)\"dev\"|\$1\"%{version}\"|g ; s|(Commit:\s+)\"unknown\"|\$1\"v%{version}\"|g ; s|(BuildTime:\s+)\"unknown\"|\$1\"${BUILD_DATE}\"|g" ${version_file}
diff -urN ${version_file}{.bak,} ||:
rm -f ${version_file}.bak

# non_working_ldflags='-ldflags "-X main.version=%{version} -X ${version_prefix}.Version=%{version} -X ${version_prefix}.GitCommitHash=v%{version} -X ${version_prefix}.BuildTime=${BUILD_DATE}"'
go build -v -buildmode=pie -mod=vendor -o headscale ./cmd/headscale

pushd %{alpha_dir}
version_file="hscontrol/types/version.go"

perl -p -i.bak -e "s|(Version:\s+)\"dev\"|\$1\"%{alpha_version}\"|g ; s|(Commit:\s+)\"unknown\"|\$1\"v%{alpha_version}\"|g ; s|(BuildTime:\s+)\"unknown\"|\$1\"${BUILD_DATE}\"|g" ${version_file}
diff -urN ${version_file}{.bak,} ||:
rm -f ${version_file}.bak
go build -v -buildmode=pie -mod=vendor -o ../headscale-0.30 ./cmd/headscale
popd

%sysusers_generate_pre %{SOURCE2} %{name} %{name}.conf

%check
./headscale version

%install
mkdir -p %{buildroot}%{_sysconfdir}/%{name}
mkdir -p %{buildroot}%{_sharedstatedir}/%{name}
install -D -m 755 -t %{buildroot}%{_bindir}/ %{name} headscale-0.30
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysusersdir}/%{name}.conf
install -D -m 644 %{SOURCE3} %{buildroot}%{_tmpfilesdir}/%{name}.conf
install -D -m 644 %{SOURCE4} %{buildroot}%{_unitdir}/%{name}.service
%if 0%{?suse_version} == 1500
install -D -m 644 %{SOURCE5} %{buildroot}%{_sysconfdir}/%{name}/config-example.yaml
install -D -m 644 %{SOURCE6} %{buildroot}%{_sysconfdir}/%{name}/config-derp.yaml
%else
install -D -m 644 %{SOURCE5} %{buildroot}/%{_distconfdir}/%{name}/config-example.yaml
install -D -m 644 %{SOURCE6} %{buildroot}/%{_distconfdir}/%{name}/derp-example.yaml
%endif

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
%license LICENSE
%doc CHANGELOG.md README.md README-0.30.md
%{_bindir}/%{name}
%{_bindir}/headscale-0.30
%dir %{_sysconfdir}/%{name}
%dir %{_sharedstatedir}/%{name}
%if 0%{?suse_version} == 1500
%{_sysconfdir}/%{name}
%else
%dir %{_distconfdir}/%{name}
%{_distconfdir}/%{name}/*
%endif
%{_sysusersdir}/%{name}.conf
%{_tmpfilesdir}/%{name}.conf
%{_unitdir}/%{name}.service

%changelog
