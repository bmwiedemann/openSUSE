#
# spec file for package openstack-ironic-python-agent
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


%global with_doc 1
%global pythons %{primary_python}
Name:           openstack-ironic-python-agent
Version:        13.0.1
Release:        0
Summary:        Ironic Python Agent Ramdisk
License:        Apache-2.0
URL:            https://docs.openstack.org/ironic-python-agent
Source0:        https://files.pythonhosted.org/packages/source/i/ironic_python_agent/ironic_python_agent-%{version}.tar.gz
Source1:        openstack-ironic-python-agent.defaultconf
Source20:       openstack-ironic-python-agent.service
BuildRequires:  %{python_module Pint >= 0.5}
BuildRequires:  %{python_module Werkzeug >= 2.0.0}
BuildRequires:  %{python_module cheroot >= 10.0.1}
BuildRequires:  %{python_module cryptography >= 2.3}
BuildRequires:  %{python_module oslo.concurrency >= 7.1.0}
BuildRequires:  %{python_module oslo.config >= 9.7.1}
BuildRequires:  %{python_module oslo.log >= 7.1.0}
BuildRequires:  %{python_module oslo.utils >= 8.2.0}
BuildRequires:  %{python_module oslotest >= 3.2.0}
BuildRequires:  %{python_module pbr >= 6.0.0}
BuildRequires:  %{python_module psutil >= 3.2.2}
BuildRequires:  %{python_module pyparsing >= 3.0.0}
BuildRequires:  %{python_module pyudev >= 0.18}
BuildRequires:  %{python_module requests >= 2.14.2}
BuildRequires:  %{python_module stestr >= 1.0.0}
BuildRequires:  %{python_module stevedore >= 1.20.0}
BuildRequires:  %{python_module tenacity >= 6.2.0}
BuildRequires:  %{python_module tooz >= 2.7.2}
BuildRequires:  %{python_module zeroconf >= 0.24.0}
BuildRequires:  openstack-macros
Requires:       python3-ironic-python-agent = %{version}-%{release}
BuildArch:      noarch
%if 0%{?suse_version}
BuildRequires:  systemd-rpm-macros
%{?systemd_requires}
%if 0%{?suse_version} > 1600
BuildRequires:  qemu-img
%else
BuildRequires:  qemu-tools
%endif
%else
BuildRequires:  systemd
Requires(post): systemd
Requires(postun): systemd
Requires(preun): systemd
%endif

%description
The ironic-python-agent works with the agent driver in Ironic to provision the node.
Starting with ironic-python-agent running on a ramdisk on the unprovisioned node,
Ironic makes API calls to ironic-python-agent to provision the machine.

%package -n python3-ironic-python-agent
Summary:        Ironic Python Agent Ramdisk - Python module
Group:          Development/Languages/Python
Requires:       python3-Pint >= 0.5
Requires:       python3-Werkzeug >= 2.0.0
Requires:       python3-cheroot >= 10.0.1
Requires:       python3-cryptography >= 2.3
Requires:       python3-oslo.concurrency >= 7.1.0
Requires:       python3-oslo.config >= 9.7.1
Requires:       python3-oslo.log >= 7.1.0
Requires:       python3-oslo.utils >= 8.2.0
Requires:       python3-pbr >= 6.0.0
Requires:       python3-psutil >= 3.2.2
Requires:       python3-pyparsing >= 3.0.0
Requires:       python3-pyudev >= 0.18
Requires:       python3-requests >= 2.14.2
Requires:       python3-stevedore >= 1.20.0
Requires:       python3-tenacity >= 6.2.0
Requires:       python3-tooz >= 2.7.2
Requires:       python3-zeroconf >= 0.24.0

%description -n python3-ironic-python-agent
The ironic-python-agent works with the agent driver in Ironic to provision the node.
Starting with ironic-python-agent running on a ramdisk on the unprovisioned node,
Ironic makes API calls to ironic-python-agent to provision the machine.

This package contains the Python module.

%if 0%{?with_doc}
%package doc
Summary:        Ironic Python Agent Ramdisk - Documentation
Group:          Documentation/HTML
BuildRequires:  python3-Sphinx
BuildRequires:  python3-openstackdocstheme
BuildRequires:  python3-sphinxcontrib-apidoc
BuildRequires:  python3-sphinxcontrib-httpdomain
BuildRequires:  python3-sphinxcontrib-pecanwsme

%description doc
The ironic-python-agent works with the agent driver in Ironic to provision the node.
Starting with ironic-python-agent running on a ramdisk on the unprovisioned node,
Ironic makes API calls to ironic-python-agent to provision the machine.

This package contains the documentation.
%endif

%prep
%autosetup -p1 -n ironic_python_agent-%{version}

%build
%py3_build

# config file generation
mkdir -p etc/ironic_python_agent
PYTHONPATH=. oslo-config-generator --config-file=tools/config/ipa-config-generator.conf

# build documentation
%if 0%{?with_doc}
PBR_VERSION=%{version} sphinx-build -b html doc/source doc/build/html
rm -rf doc/build/html/.{doctrees,buildinfo}
%endif

%install
%py3_install

# Setup directories
install -d -m 750 %{buildroot}%{_localstatedir}/{lib,log,cache}/ironic-python-agent
install -d -m 755 %{buildroot}%{_sysconfdir}/ironic-python-agent
install -d -m 755 %{buildroot}%{_sysconfdir}/ironic-python-agent/ironic-python-agent.conf.d

# install config files
install -p -D -m 644 etc/ironic_python_agent/ironic_python_agent.conf.sample %{buildroot}%{_sysconfdir}/ironic-python-agent/ironic-python-agent.conf
install -p -D -m 640 %{SOURCE1} %{buildroot}%{_sysconfdir}/ironic-python-agent/ironic-python-agent.conf.d/010-ironic-python-agent.conf

# install systemd service files
install -p -D -m 644 %{SOURCE20} %{buildroot}%{_unitdir}/openstack-ironic-python-agent.service

# install symlinks on SUSE
%if 0%{?suse_version}
mkdir -p %{buildroot}%{_sbindir}
ln -s %{_sbindir}/service %{buildroot}%{_sbindir}/rc%{name}
%endif

%pre
%service_add_pre openstack-ironic-python-agent.service

%post
%service_add_post openstack-ironic-python-agent.service

%preun
%service_del_preun openstack-ironic-python-agent.service

%postun
%service_del_postun openstack-ironic-python-agent.service

%check
stestr --test-path ironic_python_agent/tests/unit run || :

%files
%license LICENSE
%dir %attr(0750, root, root) %{_sysconfdir}/ironic-python-agent
%dir %attr(0750, root, root) %{_sysconfdir}/ironic-python-agent/ironic-python-agent.conf.d
%config(noreplace) %attr(0640, root, root) %{_sysconfdir}/ironic-python-agent/ironic-python-agent.conf
%config(noreplace) %attr(0640, root, root) %{_sysconfdir}/ironic-python-agent/ironic-python-agent.conf.d/010-ironic-python-agent.conf
%{_bindir}/ironic-python-agent
%{_bindir}/ironic-collect-introspection-data
%{_unitdir}/openstack-ironic-python-agent.service
%if 0%{?suse_version}
%{_sbindir}/rc%{name}
%endif

%files -n python3-ironic-python-agent
%license LICENSE
%{python3_sitelib}/ironic_python_agent
%{python3_sitelib}/ironic_python_agent-*.egg-info

%if 0%{?with_doc}
%files doc
%license LICENSE
%doc doc/build/html
%endif

%changelog
