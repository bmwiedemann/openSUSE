#
# spec file for package keylime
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


%global srcname keylime
# Consolidate _distconfdir and _sysconfdir
%if 0%{?_distconfdir:1}
  %define _config_norepl %{nil}
%else
  %define _distconfdir   %{_sysconfdir}
  %define _config_norepl %config(noreplace)
%endif
%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
%{?sle15_python_module_pythons}
Name:           keylime
Version:        7.14.3
Release:        0
Summary:        Open source TPM software for Bootstrapping and Maintaining Trust
License:        Apache-2.0 AND MIT AND BSD-3-Clause
URL:            https://github.com/keylime/keylime
Source0:        %{name}-%{version}.tar.xz
Source1:        keylime.xml
Source2:        %{name}-user.conf
Source3:        logrotate.%{name}
Source4:        %{name}.conf
# openSUSE adjustments for generated configuration files
Source10:       registrar.conf.diff
Source11:       verifier.conf.diff
Source12:       tenant.conf.diff
# PATCH-FIX-UPSTREAM fix-CVE-2026-137395.patch https://github.com/keylime/keylime/pull/1995 bsc#1292852 aplanas@suse.com -- reject quotes whose verification fails with an empty error
Patch0:         fix-CVE-2026-137395.patch
# PATCH-FIX-UPSTREAM fix-CVE-2026-137396.patch https://github.com/keylime/keylime/pull/1996 bsc#1292853 aplanas@suse.com -- reject quotes that omit requested or policy required PCRs
Patch1:         fix-CVE-2026-137396.patch
# PATCH-FIX-UPSTREAM fix-CVE-2026-137397.patch https://github.com/keylime/keylime/pull/1997 bsc#1292854 aplanas@suse.com -- use the signed PCR selection when verifying quotes
Patch2:         fix-CVE-2026-137397.patch
# PATCH-FIX-UPSTREAM fix-CVE-2026-137398.patch https://github.com/keylime/keylime/pull/1998 bsc#1292855 aplanas@suse.com -- validate the attributes of the attestation key
Patch3:         fix-CVE-2026-137398.patch
BuildRequires:  %{python_module Jinja2}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  firewall-macros
BuildRequires:  python-rpm-macros
BuildRequires:  sysuser-tools
Requires:       libtss2-tcti-device0
Requires:       libtss2-tcti-tabrmd0
Requires:       procps
Requires:       python3-PyYAML
Requires:       python3-SQLAlchemy
Requires:       python3-alembic
Requires:       python3-cryptography
Requires:       python3-gpg
Requires:       python3-jsonschema
Requires:       python3-lark
Requires:       python3-packaging
Requires:       python3-psutil
Requires:       python3-pyasn1
Requires:       python3-pyasn1-modules
Requires:       python3-pyzmq
Requires:       python3-requests
Requires:       python3-tornado
Requires:       python3-typing_extensions
Requires:       tpm2-0-tss
Requires:       tpm2.0-abrmd
Requires:       tpm2.0-tools
Conflicts:      rust-keylime
BuildArch:      noarch
# Test only dependencies. Not available on SLE 15 and Leap 15.
%if 0%{?suse_version} > 1500
BuildRequires:  %{python_module PyYAML}
BuildRequires:  %{python_module SQLAlchemy}
BuildRequires:  %{python_module alembic}
BuildRequires:  %{python_module cryptography}
BuildRequires:  %{python_module gpg}
BuildRequires:  %{python_module jsonschema}
BuildRequires:  %{python_module lark}
BuildRequires:  %{python_module libarchive-c}
BuildRequires:  %{python_module packaging}
BuildRequires:  %{python_module psutil}
BuildRequires:  %{python_module pyasn1-modules}
BuildRequires:  %{python_module pyasn1}
BuildRequires:  %{python_module pytest-asyncio}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module pyzmq}
BuildRequires:  %{python_module requests}
BuildRequires:  %{python_module rpm}
BuildRequires:  %{python_module tornado}
BuildRequires:  createrepo_c
BuildRequires:  gpg2
BuildRequires:  openssl
BuildRequires:  rpm-build
%endif
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
%python_subpackages

%description
Keylime is a TPM based highly scalable remote boot attestation
and runtime integrity measurement solution.

%package -n %{name}-config
Summary:        Configuration file for keylime
Requires:       python3-%{name} = %{version}
# Provides the keylime user and group used in the file attributes
Requires(pre):  %{name}-tpm_cert_store = %{version}
Conflicts:      rust-keylime

%description -n %{name}-config
Subpackage of %{name} for the shared configuration files for the agent
and the server components.

%package -n %{name}-firewalld
Summary:        Firewalld service file for keylime
Requires:       python3-%{name} = %{version}
Conflicts:      rust-keylime

%description -n %{name}-firewalld
Subpackage of %{name} for the firewalld XML service file.

%package -n %{name}-tpm_cert_store
Summary:        Certify store for the TPM
Requires:       python3-%{name} = %{version}
Conflicts:      rust-keylime
Provides:       user(keylime)
%sysusers_requires

%description -n %{name}-tpm_cert_store
Subpackage of %{name} for storing the TPM certificates.

%package -n %{name}-registrar
Summary:        Keylime registrar service
Requires:       %{name}-config = %{version}
Requires:       %{name}-logrotate = %{version}
Requires:       %{name}-tpm_cert_store = %{version}
Requires:       python3-%{name} = %{version}
Recommends:     %{name}-firewalld = %{version}
Conflicts:      rust-keylime

%description -n %{name}-registrar
Subpackage of %{name} for registrar service.

%package -n %{name}-verifier
Summary:        Keylime verifier service
Requires:       %{name}-config = %{version}
Requires:       %{name}-logrotate = %{version}
Requires:       %{name}-tpm_cert_store = %{version}
Requires:       python3-%{name} = %{version}
Recommends:     %{name}-firewalld = %{version}
Conflicts:      rust-keylime

%description -n %{name}-verifier
Subpackage of %{name} for verifier service.

%package -n %{name}-tenant
Summary:        Keylime tenant command line tool
Requires:       %{name}-config = %{version}
Requires:       %{name}-tpm_cert_store = %{version}
Requires:       python3-%{name} = %{version}
Recommends:     %{name}-firewalld = %{version}
Conflicts:      rust-keylime

%description -n %{name}-tenant
Subpackage of %{name} for tenant command line tool.

%package -n %{name}-logrotate
Summary:        Logrotate for Keylime servies
Requires:       logrotate
Conflicts:      rust-keylime

%description -n %{name}-logrotate
Subpackage of %{name} for logrotate for Keylime services

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%pyproject_wheel
%sysusers_generate_pre %{SOURCE2} %{name} %{name}-user.conf

%install
export VERSION=%{version}
%pyproject_install

rm config/agent.conf
patch -s --fuzz=0 config/registrar.conf < %{SOURCE10}
patch -s --fuzz=0 config/verifier.conf < %{SOURCE11}
patch -s --fuzz=0 config/tenant.conf < %{SOURCE12}

%python_clone -a %{buildroot}%{_bindir}/%{srcname}_attest
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_ca
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_convert_runtime_policy
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_create_policy
%python_clone -a %{buildroot}%{_bindir}/%{srcname}-policy
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_registrar
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_sign_runtime_policy
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_tenant
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_upgrade_config
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_userdata_encrypt
%python_clone -a %{buildroot}%{_bindir}/%{srcname}_verifier

%python_expand %fdupes %{buildroot}%{$python_sitelib}

for cfg in config/*.conf; do
  install -Dpm 0600 "$cfg" %{buildroot}%{_distconfdir}/%{srcname}/$(basename "$cfg")
done

install -Dpm 0644 ./services/%{srcname}_verifier.service %{buildroot}%{_unitdir}/%{srcname}_verifier.service
install -Dpm 0644 ./services/%{srcname}_registrar.service %{buildroot}%{_unitdir}/%{srcname}_registrar.service

install -Dpm 0644 %{SOURCE1} %{buildroot}%{_prefix}/lib/firewalld/services/%{srcname}.xml
install -Dpm 0644 %{SOURCE2} %{buildroot}%{_sysusersdir}/%{name}-user.conf
install -Dpm 0644 %{SOURCE3} %{buildroot}%{_distconfdir}/logrotate.d/%{name}
install -Dpm 0644 %{SOURCE4} %{buildroot}%{_tmpfilesdir}/%{name}.conf

mkdir -p %{buildroot}%{_prefix}/lib/%{srcname}
install -d -m 0755 %{buildroot}%{_prefix}/lib/%{srcname}/tpm_cert_store
install -p -m 0644 ./tpm_cert_store/* %{buildroot}%{_prefix}/lib/%{srcname}/tpm_cert_store/
%fdupes %{buildroot}%{_prefix}/lib/%{srcname}/

%if 0%{?suse_version} > 1500
%check
%{python_expand export PYTHONPATH=%{buildroot}%{$python_sitelib}
export KEYLIME_CONF_DIR=$PWD/test-conf-$python
mkdir -p $KEYLIME_CONF_DIR
export KEYLIME_VERIFIER_CONFIG=$KEYLIME_CONF_DIR/verifier.conf
export KEYLIME_TENANT_CONFIG=$KEYLIME_CONF_DIR/tenant.conf
export KEYLIME_REGISTRAR_CONFIG=$KEYLIME_CONF_DIR/registrar.conf
export KEYLIME_CA_CONFIG=$KEYLIME_CONF_DIR/ca.conf
export KEYLIME_LOGGING_CONFIG=$KEYLIME_CONF_DIR/logging.conf
export KEYLIME_DIR=$PWD/test-keylime-dir-$python
$python -m keylime.cmd.convert_config --defaults --out $KEYLIME_CONF_DIR --templates templates
# tpm2.0-tools is not built for i586 and a noarch package cannot
# require it on some architectures only. Leave out the tests that run
# tpm2_eventlog and tpm2_startup: the two files, and the tenant test
# whose Tenant() loads the tpm2_eventlog parser.
$python -m pytest -v -rs \
  --ignore=test/test_create_mb_policy.py \
  --ignore=test/test_mba_parsing.py \
  --deselect=test/test_request_timeout.py::TestTenantTimeout::test_tenant_timeout_initialization \
  test
}
%endif

%pre
%python_libalternatives_reset_alternative %{srcname}_attest
%python_libalternatives_reset_alternative %{srcname}_ca
%python_libalternatives_reset_alternative %{srcname}_convert_runtime_policy
%python_libalternatives_reset_alternative %{srcname}_create_policy
%python_libalternatives_reset_alternative %{srcname}-policy
%python_libalternatives_reset_alternative %{srcname}_registrar
%python_libalternatives_reset_alternative %{srcname}_sign_runtime_policy
%python_libalternatives_reset_alternative %{srcname}_tenant
%python_libalternatives_reset_alternative %{srcname}_upgrade_config
%python_libalternatives_reset_alternative %{srcname}_userdata_encrypt
%python_libalternatives_reset_alternative %{srcname}_verifier

%post
%python_install_alternative %{srcname}_attest
%python_install_alternative %{srcname}_ca
%python_install_alternative %{srcname}_convert_runtime_policy
%python_install_alternative %{srcname}_create_policy
%python_install_alternative %{srcname}-policy
%python_install_alternative %{srcname}_registrar
%python_install_alternative %{srcname}_sign_runtime_policy
%python_install_alternative %{srcname}_tenant
%python_install_alternative %{srcname}_upgrade_config
%python_install_alternative %{srcname}_userdata_encrypt
%python_install_alternative %{srcname}_verifier

%postun
%python_uninstall_alternative %{srcname}_attest
%python_uninstall_alternative %{srcname}_ca
%python_uninstall_alternative %{srcname}_convert_runtime_policy
%python_uninstall_alternative %{srcname}_create_policy
%python_uninstall_alternative %{srcname}-policy
%python_uninstall_alternative %{srcname}_registrar
%python_uninstall_alternative %{srcname}_sign_runtime_policy
%python_uninstall_alternative %{srcname}_tenant
%python_uninstall_alternative %{srcname}_upgrade_config
%python_uninstall_alternative %{srcname}_userdata_encrypt
%python_uninstall_alternative %{srcname}_verifier

%post -n %{srcname}-firewalld
%firewalld_reload

%pre -n %{srcname}-tpm_cert_store -f %{srcname}.pre

%post -n %{srcname}-tpm_cert_store
%tmpfiles_create %{_tmpfilesdir}/%{srcname}.conf

%pre -n %{srcname}-verifier
%service_add_pre %{srcname}_verifier.service

%post -n %{srcname}-verifier
%service_add_post %{srcname}_verifier.service

%preun -n %{srcname}-verifier
%service_del_preun %{srcname}_verifier.service

%postun -n %{srcname}-verifier
%service_del_postun %{srcname}_verifier.service

%pre -n %{srcname}-registrar
%service_add_pre %{srcname}_registrar.service

%post -n %{srcname}-registrar
%service_add_post %{srcname}_registrar.service

%preun -n %{srcname}-registrar
%service_del_preun %{srcname}_registrar.service

%postun -n %{srcname}-registrar
%service_del_postun %{srcname}_registrar.service

%files %{python_files}
%doc README.md
%license LICENSE
%python_alternative %{_bindir}/%{srcname}_attest
%python_alternative %{_bindir}/%{srcname}_ca
%python_alternative %{_bindir}/%{srcname}_convert_runtime_policy
%python_alternative %{_bindir}/%{srcname}_create_policy
%python_alternative %{_bindir}/%{srcname}-policy
%python_alternative %{_bindir}/%{srcname}_registrar
%python_alternative %{_bindir}/%{srcname}_sign_runtime_policy
%python_alternative %{_bindir}/%{srcname}_tenant
%python_alternative %{_bindir}/%{srcname}_upgrade_config
%python_alternative %{_bindir}/%{srcname}_userdata_encrypt
%python_alternative %{_bindir}/%{srcname}_verifier
%{python_sitelib}/keylime
%{python_sitelib}/keylime-*.dist-info

%files -n %{srcname}-config
%dir %attr(0750,root,keylime) %{_distconfdir}/%{srcname}
%_config_norepl %attr(0640,root,keylime) %{_distconfdir}/%{srcname}/ca.conf
%_config_norepl %attr(0640,root,keylime) %{_distconfdir}/%{srcname}/logging.conf

%files -n %{srcname}-firewalld
%dir %{_prefix}/lib/firewalld
%dir %{_prefix}/lib/firewalld/services
%{_prefix}/lib/firewalld/services/%{srcname}.xml

%files -n %{srcname}-tpm_cert_store
%dir %{_prefix}/lib/%{srcname}
%dir %{_prefix}/lib/%{srcname}/tpm_cert_store
%{_prefix}/lib/%{srcname}/tpm_cert_store/*
# We use this subpackage to store other unrelated things, as far as is
# required by all the services
%{_sysusersdir}/%{srcname}-user.conf
%{_tmpfilesdir}/%{srcname}.conf

%files -n %{srcname}-registrar
%dir %attr(0750,root,keylime) %{_distconfdir}/%{srcname}
%_config_norepl %attr(0640,root,keylime) %{_distconfdir}/%{srcname}/registrar.conf
%{_unitdir}/%{srcname}_registrar.service

%files -n %{srcname}-verifier
%dir %attr(0750,root,keylime) %{_distconfdir}/%{srcname}
%_config_norepl %attr(0640,root,keylime) %{_distconfdir}/%{srcname}/verifier.conf
%{_unitdir}/%{srcname}_verifier.service

%files -n %{srcname}-tenant
%dir %attr(0750,root,keylime) %{_distconfdir}/%{srcname}
%_config_norepl %attr(0640,root,keylime) %{_distconfdir}/%{srcname}/tenant.conf

%files -n %{srcname}-logrotate
%_config_norepl %{_distconfdir}/logrotate.d/%{srcname}

%changelog
