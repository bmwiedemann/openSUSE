#
# spec file for package matrix-synapse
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


%if 0%{?suse_version} >= 1699
%bcond_without use_poetry_for_dependencies
%else
%bcond_with    use_poetry_for_dependencies
%endif

# NOTE: Keep this is in the same order as pyproject.toml.
# keep in sync with poetry.lock
# if we do not have the version yet for the locked version
# add it as TODO
%if %{with use_poetry_for_dependencies}
%global automat_version               22.10.0
%global joserfc_version               1.7.7
%global certifi_version               2026.10.19
%global beautifulsoup4_version        4.13.0
%global Twisted_version               24.7.0
%global Jinja2_version                3.1.5
%global Pillow_version                13.0.0
%global PyYAML_version                6.0.3
%global attrs_version                 26.1.0
%global bcrypt_version                5.0.0
%global bleach_version                6.1.0
%global canonicaljson_version         2.0.0
%global cryptography_version          46.0.7
%global immutabledict_version         4.2.1
%global idna_version                  3.11
%global ijson_version                 3.4.0.post0
%global jsonschema_version            4.25.1
%global matrix_common_version         1.3.0
%global matrix_common_max_version     2
%global msgpack_version               1.2.4
%global netaddr_version               1.3.0
%global phonenumbers_version          9.0.15
%global prometheus_client_version     0.23.1
%global psutil_version                2.0.0
%global pyOpenSSL_version             25.3.0
%global pyasn1_version                0.6.0
%global pyasn1_modules_version        0.3.0
%global pymacaroons_version           0.13.0
%global service_identity_version      24.1.0
%global signedjson_version            1.1.4
%global signedjson_max_version        2
%global sortedcontainers_version      2.4.0
%global systemd_version               235
%global typing_extensions_version     4.1.1
%global treq_version                  23.11.0
%global unpaddedbase64_version        2.1.0
%global matrix_synapse_ldap3_version  0.3.0
%global packaging_version             24.0
%global psycopg2_version              2.9.9
%global pysaml2_version               7.5.0
%global Authlib_version               1.9.1
# TODO: 2.46.0
%global sentry_sdk_version            2.39.0
%global PyJWT_version                 2.6.0
%global jaeger_client_version         4.8.0
%global opentracing_version           2.4.0
%global hiredis_version               3.3.1
# TODO: 1.4.11
%global txredisapi_version            1.4.12
%global Pympler_version               1.0.1
%global pydantic_version              2.14.1
%global pydantic_core_version         2.50.1
%global python_multipart_version      0.0.26
# TODO: 2026.9.1
%global rpds_py_verison               2026.6.0
## indirect dependencies which need to be guarded for matrix-synapse to work
# pysaml2
%global defusedxml_version            0.7.1
%global pytz_version                  2025.2
# Transitive dependency constraints
# These dependencies aren't directly required by Synapse.
# However, in order for Synapse to build, Synapse requires a higher minimum version
# for these dependencies than the minimum specified by the direct dependency.
# We should periodically check to see if these dependencies are still necessary and
# remove any that are no longer required.
# via cryptography
%global cffi_version                  2.0.0
# via signedjson
%global pynacl_version                1.6.1
# packaging
%global pyparsing_version             2.4
# jsonschema
%global pyrsistent_version            0.20.0
# 2.16.0+ no longer vendors urllib3, avoiding Python 3.10+ incompatibility
%global requests_version              2.16.0
# via treq; 1.26.5 fixes Python 3.10+ collections.abc compatibility
%global urllib3_version               2.7.0
# 5.2 is the current version in Debian oldstable. If we don't care to support that, then 5.4 is
# the minimum version from Ubuntu 22.04 and RHEL 9. (as of 2025-12)
# When bumping this version to 6.2 or above, refer to https://github.com/element-hq/synapse/pull/19274
# for details of Synapse improvements that may be unlocked. Particularly around the use of `|`
# syntax with zope interface types.
# via twisted
%global zope_interface_version        5.2
# via jaeger-client
%global thrift_version                0.10
# via jaeger-client
%global tornado_version               6.6.1
%else
# some version locks based on pyproject.toml
%global automat_version               22.10.0
%global joserfc_version               1.7.7
%global rpds_py_verison               2026.9.1
%global certifi_version               2026.10.19
%global beautifulsoup4_version        4.13.0
%global Jinja2_version                3.0
%global Pillow_version                13.0.0
%global PyYAML_version                5.3
%global Twisted_version               23.8.0
%global attrs_version                 22.1.0
%global bcrypt_version                3.1.7
%global bleach_version                1.4.3
%global canonicaljson_version         2.0.0
%global cryptography_version          3.4.7
%global immutabledict_version         2.0
%global idna_version                  2.5
%global ijson_version                 3.2.0
%global jsonschema_version            3.0.0
%global matrix_common_version         1.3.0
%global matrix_common_max_version     2
%global msgpack_version               1.2.4
%global netaddr_version               0.7.18
%global phonenumbers_version          8.13.37
%global prometheus_client_version     0.6.0
%global psutil_version                2.0.0
%global pyOpenSSL_version             16.2.0
%global pyasn1_version                0.1.9
%global pyasn1_modules_version        0.0.7
%global pymacaroons_version           0.13.0
%global service_identity_version      18.1.0
%global signedjson_version            1.1.0
%global signedjson_max_version        2
%global sortedcontainers_version      2.0.5
%global systemd_version               231
%global typing_extensions_version     3.10.0
%global treq_version                  21.5.0
%global unpaddedbase64_version        2.1.0
%global matrix_synapse_ldap3_version  0.2.1
%global packaging_version             20.0
%global psycopg2_version              2.9.5
%global pysaml2_version               4.5.0
%global Authlib_version               1.6.11
%global sentry_sdk_version            1.5.11
%global PyJWT_version                 1.6.4
%global jaeger_client_version         4.2.0
%global opentracing_version           2.2.0
%global hiredis_version               2.0.0
%global txredisapi_version            1.4.12
%global Pympler_version               1.0.1
%global pydantic_version              1.7.4
%global pydantic_core_version         2.50.1
%global python_multipart_version      0.0.9
## indirect dependencies which need to be guarded for matrix-synapse to work
# pysaml2
%global defusedxml_version            0.7.1
%global pytz_version                  2018.3
# Transitive dependency constraints
# These dependencies aren't directly required by Synapse.
# However, in order for Synapse to build, Synapse requires a higher minimum version
# for these dependencies than the minimum specified by the direct dependency.
# We should periodically check to see if these dependencies are still necessary and
# remove any that are no longer required.
# via cryptography
%global cffi_version                  1.15
# via signedjson
%global pynacl_version                1.3
# packaging
%global pyparsing_version             2.4
# jsonschema
%global pyrsistent_version            0.18.0
# 2.16.0+ no longer vendors urllib3, avoiding Python 3.10+ incompatibility
%global requests_version              2.16.0
# via treq; 1.26.5 fixes Python 3.10+ collections.abc compatibility
%global urllib3_version               1.26.5
# 5.2 is the current version in Debian oldstable. If we don't care to support that, then 5.4 is
# the minimum version from Ubuntu 22.04 and RHEL 9. (as of 2025-12)
# When bumping this version to 6.2 or above, refer to https://github.com/element-hq/synapse/pull/19274
# for details of Synapse improvements that may be unlocked. Particularly around the use of `|`
# syntax with zope interface types.
# via twisted
%global zope_interface_version        5.2
# via jaeger-client
%global thrift_version                0.10
# via jaeger-client
%global tornado_version               6.0
%endif

%define requires_peq() %(echo '%*' | LC_ALL=C xargs -r rpm -q --whatprovides --qf 'Requires: %%{name} = %%{epoch}:%%{version}\\n' | sed -e 's/ (none):/ /' -e 's/ 0:/ /' | grep -v "is not")

%if 0%{?suse_version} >= 1600
%define use_python %{primary_python}
%else
%define use_python python311
%endif

%define python_binary %{_bindir}/python%{python_bin_suffix}
%define pythons %{use_python}

# These come from matrix-synapse's CONDITIONAL_REQUIREMENTS.
# missing deps
%if 0%{?suse_version} >= 1550
%bcond_without synapse_oidc
%else
%bcond_with    synapse_oidc
%endif
%bcond_with    synapse_redis
%bcond_with    synapse_opentracing
%bcond_with    synapse_sentry
# matrix-synapse-ldap isn't packaged on openSUSE.
%bcond_with    synapse_ldap

## Package updates
#
# * Update version in _service to the most recent released one
# * Call `osc service dr`
# * Update changelog manually from
#   https://github.com/matrix-org/synapse/releases or synapse/CHANGES.md
# * Commit+submit

%define         modname synapse
%define         pkgname matrix-synapse
%define         eggname matrix_synapse
Name:           %{pkgname}
Version:        1.167.1
Release:        0
Summary:        Matrix protocol reference homeserver
License:        AGPL-3.0-or-later
Group:          Productivity/Networking/Instant Messenger
URL:            https://github.com/element-hq/synapse
Source0:        %{pkgname}-%{version}.tar.xz
Source1:        vendor.tar.zst
Source47:       matrix-synapse-user.conf
Source48:       README.SUSE
Source49:       matrix-synapse.tmpfiles.d
Source50:       %{pkgname}.service
Source51:       matrix-synapse-generate-config.sh
# track series file so we can easily use quilt
# cd synapse ; ln -s .. patches ; quilt push -a
# to clean up your working copy afterwards: git reset --hard ; rm -rv .pc patches
Source99:       series
Patch0:         matrix-synapse-1.4.1-paths.patch
Patch1:         0001-pyo3-Disable-abi3-feature.patch
Patch2:         0002-Build-RustExtension-with-debug-symbols.patch
Patch3:         bump-reqwest.patch
# https://github.com/matrix-org/synapse/pull/10719
# disable by marking as source until we get a decision upstream
Source100:      10719-Fix-instert-of-duplicate-key-into-event_json.patch
BuildRequires:  %{use_python}-base >= 3.11
BuildRequires:  %{use_python}-devel
BuildRequires:  %{use_python}-pip
BuildRequires:  %{use_python}-poetry-core >= 1.1.0
BuildRequires:  %{use_python}-setuptools
BuildRequires:  %{use_python}-wheel
BuildRequires:  cargo-packaging
#global rust_version 1.84
%if "%{?rust_version}" == ""
BuildRequires:  cargo
%else
# workaround for:
# zypper in cargo1.79 cargo cargo-packaging
# Problem: 1: the to be installed cargo-1.81.0-150500.27.21.1.x86_64 obsoletes 'cargo1.79' provided by the to be installed cargo1.79-1.79.0-150500.11.3.1.x86_64
#   Solution 1: do not install cargo1.79-1.79.0-150500.11.3.1.x86_64
#   Solution 2: do not install cargo-1.81.0-150500.27.21.1.x86_64
#
#!BuildIgnore: cargo
#!BuildIgnore: rust
BuildRequires:  cargo%{rust_version}
%endif
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
BuildRequires:  systemd-rpm-macros
BuildRequires:  sysuser-shadow
BuildRequires:  sysuser-tools
BuildRequires:  unzip
%{?systemd_ordering}
%{sysusers_requires}
%requires_peq   %{use_python}-base
BuildRequires:  %{use_python}-setuptools-rust >= 1.3
# NOTE: Keep this is in the same order as pyproject.toml.
# some version locks based on poetry.lock
BuildRequires:  %{use_python}-Jinja2 >= %{Jinja2_version}
%requires_peq   %{use_python}-Jinja2
BuildRequires:  %{use_python}-Pillow >= %{Pillow_version}
%requires_peq   %{use_python}-Pillow
BuildRequires:  %{use_python}-PyYAML >= %{PyYAML_version}
%requires_peq   %{use_python}-PyYAML
BuildRequires:  %{use_python}-Twisted >= %{Twisted_version}
%requires_peq   %{use_python}-Twisted
BuildRequires:  %{use_python}-attrs >= %{attrs_version}
%requires_peq   %{use_python}-attrs
BuildRequires:  %{use_python}-bcrypt >= %{bcrypt_version}
%requires_peq   %{use_python}-bcrypt
BuildRequires:  %{use_python}-bleach >= %{bleach_version}
%requires_peq   %{use_python}-bleach
BuildRequires:  (%{use_python}-canonicaljson >= %{canonicaljson_version})
%requires_peq   %{use_python}-canonicaljson
BuildRequires:  %{use_python}-certifi >= %{certifi_version}
%requires_peq   %{use_python}-certifi
BuildRequires:  %{use_python}-cryptography >= %{cryptography_version}
%requires_peq   %{use_python}-cryptography
BuildRequires:  (%{use_python}-immutabledict >= %{immutabledict_version})
%requires_peq   %{use_python}-immutabledict
BuildRequires:  %{use_python}-idna >= %{idna_version}
%requires_peq   %{use_python}-idna
BuildRequires:  %{use_python}-ijson >= %{ijson_version}
%requires_peq   %{use_python}-ijson
BuildRequires:  %{use_python}-joserfc >= %{joserfc_version}
%requires_peq   %{use_python}-joserfc
BuildRequires:  %{use_python}-jsonschema >= %{jsonschema_version}
%requires_peq   %{use_python}-jsonschema
BuildRequires:  (%{use_python}-matrix_common >= %{matrix_common_version} with %{use_python}-matrix_common <  %{matrix_common_max_version})
%requires_peq   %{use_python}-matrix_common
BuildRequires:  (%{use_python}-python-multipart >= %{python_multipart_version})
%requires_peq   %{use_python}-python-multipart
BuildRequires:  %{use_python}-msgpack >= %{msgpack_version}
%requires_peq   %{use_python}-msgpack
BuildRequires:  %{use_python}-netaddr >= %{netaddr_version}
%requires_peq   %{use_python}-netaddr
BuildRequires:  %{use_python}-phonenumbers >= %{phonenumbers_version}
%requires_peq   %{use_python}-phonenumbers
BuildRequires:  %{use_python}-prometheus_client >= %{prometheus_client_version}
%requires_peq   %{use_python}-prometheus_client
BuildRequires:  %{use_python}-psutil >= %{psutil_version}
%requires_peq   %{use_python}-psutil
BuildRequires:  %{use_python}-pyOpenSSL >= %{pyOpenSSL_version}
%requires_peq   %{use_python}-pyOpenSSL
BuildRequires:  %{use_python}-pyasn1 >= %{pyasn1_version}
%requires_peq   %{use_python}-pyasn1
BuildRequires:  %{use_python}-pyasn1-modules >= %{pyasn1_modules_version}
%requires_peq   %{use_python}-pyasn1-modules
BuildRequires:  %{use_python}-pymacaroons >= %{pymacaroons_version}
%requires_peq   %{use_python}-pymacaroons
BuildRequires:  %{use_python}-service_identity >= %{service_identity_version}
%requires_peq   %{use_python}-service_identity
BuildRequires:  (%{use_python}-signedjson >= %{signedjson_version} with %{use_python}-signedjson < %{signedjson_max_version})
%requires_peq   %{use_python}-signedjson
BuildRequires:  %{use_python}-sortedcontainers >= %{sortedcontainers_version}
%requires_peq   %{use_python}-sortedcontainers
BuildRequires:  %{use_python}-systemd  >= %{systemd_version}
%requires_peq   %{use_python}-systemd
BuildRequires:  %{use_python}-typing_extensions >= %{typing_extensions_version}
%requires_peq   %{use_python}-typing_extensions
BuildRequires:  %{use_python}-treq >= %{treq_version}
%requires_peq   %{use_python}-treq
BuildRequires:  %{use_python}-unpaddedbase64 >= %{unpaddedbase64_version}
%requires_peq   %{use_python}-unpaddedbase64
BuildRequires:  %{use_python}-rpds-py >= %{rpds_py_verison}
%requires_peq   %{use_python}-rpds-py
# Specify all CONDITIONAL_REQUIREMENTS (we Require them to avoid no-recommends
# breaking very commonly-used bits of matrix-synapse such as postgresql).
%if %{with synapse_ldap}
BuildRequires:  %{use_python}-matrix-synapse-ldap3 >= %{matrix_synapse_ldap3_version}
%requires_peq   %{use_python}-matrix-synapse-ldap3
%endif
BuildRequires:  %{use_python}-packaging >= %{packaging_version}
%requires_peq   %{use_python}-packaging
BuildRequires:  %{use_python}-pydantic-core >= %{pydantic_core_version}
%requires_peq   %{use_python}-pydantic-core
BuildRequires:  %{use_python}-pydantic >= %{pydantic_version}
%requires_peq   %{use_python}-pydantic
BuildRequires:  %{use_python}-psycopg2 >= %{psycopg2_version}
%requires_peq   %{use_python}-psycopg2
BuildRequires:  %{use_python}-pysaml2 >= %{pysaml2_version}
%requires_peq   %{use_python}-pysaml2
%if %{with synapse_oidc}
BuildRequires:  %{use_python}-Authlib >= %{Authlib_version}
%requires_peq   %{use_python}-Authlib
%endif
BuildRequires:  %{use_python}-beautifulsoup4 >= %{beautifulsoup4_version}
%requires_peq   %{use_python}-beautifulsoup4
%if %{with synapse_sentry}
BuildRequires:  %{use_python}-sentry-sdk >= %{sentry_sdk_version}
%requires_peq   %{use_python}-sentry-sdk
%endif
%if %{with synapse_opentracing}
BuildRequires:  %{use_python}-jaeger-client >= %{jaeger_client_version}
%requires_peq   %{use_python}-jaeger-client
BuildRequires:  %{use_python}-opentracing   >= %{opentracing_version}
%requires_peq   %{use_python}-opentracing
BuildRequires:  %{use_python}-tornado >= %{tornado_version}
%requires_peq   %{use_python}-tornado
BuildRequires:  %{use_python}-thrift >= %{thrift_version}
%requires_peq   %{use_python}-thrift
%endif
%if %{with synapse_redis}
BuildRequires:  %{use_python}-hiredis >= %{hiredis_version}
%requires_peq   %{use_python}-hiredis
BuildRequires:  %{use_python}-txredisapi >= %{txredisapi_version}
%requires_peq   %{use_python}-txredisapi
%endif
BuildRequires:  %{use_python}-Pympler >= %{Pympler_version}
%requires_peq   %{use_python}-Pympler
## indirect dependencies which need to be guarded for matrix-synapse to work
BuildRequires:  %{use_python}-defusedxml >= %{defusedxml_version}
%requires_peq   %{use_python}-defusedxml
BuildRequires:  %{use_python}-pytz >= %{pytz_version}
%requires_peq   %{use_python}-pytz
BuildRequires:  %{use_python}-cffi >= %{cffi_version}
%requires_peq   %{use_python}-cffi
BuildRequires:  %{use_python}-PyNaCl >= %{pynacl_version}
%requires_peq   %{use_python}-PyNaCl
BuildRequires:  %{use_python}-pyparsing >= %{pyparsing_version}
%requires_peq   %{use_python}-pyparsing
BuildRequires:  %{use_python}-pyrsistent >= %{pyrsistent_version}
%requires_peq   %{use_python}-pyrsistent
BuildRequires:  %{use_python}-requests >= %{requests_version}
%requires_peq   %{use_python}-requests
BuildRequires:  %{use_python}-urllib3 >= %{urllib3_version}
%requires_peq   %{use_python}-urllib3
BuildRequires:  %{use_python}-zope.interface >= %{zope_interface_version}
%requires_peq   %{use_python}-zope.interface
# BuildRequires:  %%{use_python}- >= %{}
# %%requires_peq   %%{use_python}-
# We only provide/obsolete python2 to ensure that users upgrade.
Obsoletes:      python2-matrix-synapse < %{version}-%{release}
Provides:       python2-matrix-synapse = %{version}-%{release}
Obsoletes:      %{use_python}-matrix-synapse < %{version}-%{release}
Provides:       %{use_python}-matrix-synapse = %{version}-%{release}

%description
Synapse is a Python-based reference "homeserver" implementation of
Matrix. Matrix is a system for federated Instant Messaging and VoIP.

%prep
%autosetup -p1 -a1

# Remove all un-needed #!-lines.
find synapse/ -type f -not -path './vendor/**' -exec sed -i '1{/^#!/d}' {} \;
# Replace all #!/usr/bin/env lines to use #!/usr/bin/$1 directly.
find ./ -type f -not -path './vendor/**' -exec \
	sed -i '1s|^#!/usr/bin/env |#!/usr/bin/|' {} \;
# Force the usage of the default python3 sys executable
find ./ -type f -not -path './vendor/**' \
	-exec sed -i '1s|^#!/usr/bin/python.*$|#!%{python_binary}|' {} \;

# Update the python flavour in the service file.
sed -i 's|@PYTHON_FLAVOR@|%{python_binary}|g' %{S:50}

%build
export RUSTFLAGS="%{build_rustflags}"
%pyproject_wheel
%sysusers_generate_pre %{SOURCE47} %{name}

%install
cp %{S:48} README.SUSE
# We install scripts into /usr/lib to avoid silly conflicts with other pkgs.
install -d -m 0755 %{buildroot}%{_libexecdir}/%{pkgname}
%pyproject_install

perl -p -i -e 's|Requires-Dist: setuptools-rust.*\n||g' \
  %{buildroot}%{python_sitearch}/%{eggname}-*-info/METADATA

install -d -m 0755 %{buildroot}%{_bindir} %{buildroot}%{_libexecdir}/%{pkgname}/
# move scripts to the old place.
mv %{buildroot}%{_bindir}/* %{buildroot}%{_libexecdir}/%{pkgname}/
# While we provide a systemd service, link synctl so it's simpler to use.
ln -s %{_libexecdir}/%{pkgname}/synctl %{buildroot}%{_bindir}/synctl

# Install default matrix-synapse configuration.
# TODO: Switch to the debian default config.
install -d -m 0750 \
  %{buildroot}%{_sysconfdir}/%{pkgname}/ \
  %{buildroot}%{_sysconfdir}/%{pkgname}/{conf,keys}.d/
install -D -m 0640 contrib/systemd/log_config.yaml %{buildroot}%{_sysconfdir}/%{pkgname}/log.yaml
install -D -m 0640 contrib/systemd/log_config.yaml %{buildroot}%{_sysconfdir}/%{pkgname}/log.systemd.yaml
install -D -m 0640 contrib/example_log_config.yaml %{buildroot}%{_sysconfdir}/%{pkgname}/log.file.yaml

# Man pages.
install -D -m 0644 -t %{buildroot}%{_mandir}/man1 debian/*.1

# system configuration.
mkdir -p %{buildroot}%{_sbindir}
ln -s %{_sbindir}/service %{buildroot}%{_sbindir}/rc%{pkgname}
#
install -D -m 0644 %{S:50} %{buildroot}%{_unitdir}/%{pkgname}.service
install -D -m 0644 %{S:49} %{buildroot}%{_tmpfilesdir}/%{pkgname}.conf
install -D -m 0644 %{SOURCE47} %{buildroot}%{_sysusersdir}/%{name}.conf
#
install -D -m 0755 %{S:51} %{buildroot}%{_sbindir}/matrix-synapse-generate-config

# User directory.
install -d -m 0750 %{buildroot}%{_rundir}/%{pkgname}
install -d -m 0750 %{buildroot}%{_localstatedir}/lib/%{pkgname}
install -d -m 0750 %{buildroot}%{_localstatedir}/log/%{pkgname}

%fdupes %{buildroot}%{python3_sitearch}

%pre -f %{name}.pre
%service_add_pre %{pkgname}.service

%post
%tmpfiles_create %{_tmpfilesdir}/%{pkgname}.conf
%service_add_post %{pkgname}.service

%preun
%service_del_preun %{pkgname}.service

%postun
%service_del_postun %{pkgname}.service

%files -n %{pkgname}
%doc *.rst CHANGES.md README.SUSE
%license LICENSE*
%config(noreplace) %attr(-,root,synapse) %{_sysconfdir}/%{pkgname}/
%dir %attr(0750,%{modname},%{modname}) %{_localstatedir}/lib/%{pkgname}
%dir %attr(0750,%{modname},%{modname}) %{_localstatedir}/log/%{pkgname}
%{python_sitearch}/%{modname}
%{python_sitearch}/%{eggname}-*-info
# Python helper scripts.
%{_bindir}/synctl
%{_libexecdir}/%{pkgname}
# systemd service.
%{_sbindir}/rc%{pkgname}
%{_sbindir}/matrix-synapse-generate-config
%{_unitdir}/%{pkgname}.service
%{_sysusersdir}/%{name}.conf
%{_tmpfilesdir}/%{pkgname}.conf
# Man pages.
%{_mandir}/man*/*
%ghost %dir %attr(750,%{modname},%{modname}) /run/matrix-synapse

%changelog
