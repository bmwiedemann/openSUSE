#
# spec file for package openstack-ironic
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


%global pythons %{primary_python}
Name:           openstack-ironic
Version:        40.0.0
Release:        0
Summary:        Openstack Provisioning of Bare Metal Servers
License:        Apache-2.0
URL:            https://docs.openstack.org/ironic
Source0:        https://files.pythonhosted.org/packages/source/i/ironic/ironic-%{version}.tar.gz
Source2:        openstack-ironic.logrotate
Source3:        openstack-ironic.tmpfiles
Source4:        openstack-ironic.defaultconf
Source5:        openstack-ironic.README.config
# systemd service files
Source6:        openstack-ironic-api.service
Source7:        openstack-ironic-conductor.service
BuildRequires:  %{python_module Jinja2 >= 3.1.6}
BuildRequires:  %{python_module PyYAML >= 6.0.2}
BuildRequires:  %{python_module SQLAlchemy >= 2.0.0}
BuildRequires:  %{python_module WebOb >= 1.7.1}
BuildRequires:  %{python_module alembic >= 1.4.2}
BuildRequires:  %{python_module automaton >= 1.9.0}
BuildRequires:  %{python_module bcrypt >= 3.1.3}
BuildRequires:  %{python_module cheroot >= 10.0.1}
BuildRequires:  %{python_module cinderclient}
BuildRequires:  %{python_module construct >= 2.9.39}
BuildRequires:  %{python_module cotyledon >= 2.0.0}
BuildRequires:  %{python_module ddt >= 1.2.1}
BuildRequires:  %{python_module eventlet}
BuildRequires:  %{python_module fixtures >= 3.0.0}
BuildRequires:  %{python_module futurist >= 3.2.0}
#BuildRequires:  %{python_module glanceclient}
BuildRequires:  %{python_module httpx >= 0.24.0}
BuildRequires:  %{python_module iso8601}
BuildRequires:  %{python_module jsonpatch >= 1.16}
BuildRequires:  %{python_module jsonschema >= 4.0.0}
BuildRequires:  %{python_module keystoneauth1 >= 5.17.0}
BuildRequires:  %{python_module keystonemiddleware >= 9.5.0}
BuildRequires:  %{python_module lark >= 1.2.2}
BuildRequires:  %{python_module microversion-parse >= 1.0.1}
BuildRequires:  %{python_module netaddr >= 0.9.0}
BuildRequires:  %{python_module openstacksdk >= 4.9.0}
BuildRequires:  %{python_module os-service-types >= 1.7.0}
BuildRequires:  %{python_module os-traits >= 0.4.0}
BuildRequires:  %{python_module oslo.concurrency >= 4.2.0}
BuildRequires:  %{python_module oslo.config >= 10.8.0}
BuildRequires:  %{python_module oslo.context >= 2.22.0}
BuildRequires:  %{python_module oslo.db >= 9.1.0}
BuildRequires:  %{python_module oslo.i18n >= 3.20.0}
BuildRequires:  %{python_module oslo.log >= 4.3.0}
BuildRequires:  %{python_module oslo.messaging >= 14.1.0}
BuildRequires:  %{python_module oslo.middleware >= 3.31.0}
BuildRequires:  %{python_module oslo.policy >= 6.0.0}
BuildRequires:  %{python_module oslo.reports >= 1.18.0}
BuildRequires:  %{python_module oslo.rootwrap}
BuildRequires:  %{python_module oslo.serialization >= 2.25.0}
BuildRequires:  %{python_module oslo.service >= 4.5.0}
BuildRequires:  %{python_module oslo.upgradecheck >= 1.3.0}
BuildRequires:  %{python_module oslo.utils >= 10.2.0}
BuildRequires:  %{python_module oslo.versionedobjects >= 3.12.0}
BuildRequires:  %{python_module oslotest >= 3.2.0}
BuildRequires:  %{python_module osprofiler >= 1.5.0}
BuildRequires:  %{python_module pbr >= 6.1.1}
BuildRequires:  %{python_module pecan >= 1.0.0}
BuildRequires:  %{python_module psutil >= 3.2.2}
BuildRequires:  %{python_module pycdlib >= 1.11.0}
BuildRequires:  %{python_module pyparsing >= 3.0.0}
BuildRequires:  %{python_module pysendfile}
BuildRequires:  %{python_module pytz}
BuildRequires:  %{python_module requests >= 2.18.0}
BuildRequires:  %{python_module rfc3986 >= 1.2.0}
BuildRequires:  %{python_module stestr >= 2.0.0}
BuildRequires:  %{python_module stevedore >= 5.6.0}
BuildRequires:  %{python_module sushy >= 5.14.0}
BuildRequires:  %{python_module websockify >= 0.9.0}
#BuildRequires:  %{python_module swiftclient}
BuildRequires:  %{python_module tenacity >= 6.3.1}
BuildRequires:  %{python_module testtools >= 2.5.0}
BuildRequires:  %{python_module tooz >= 2.7.0}
BuildRequires:  %{python_module zeroconf >= 0.24.0}
BuildRequires:  openstack-macros
Requires:       logrotate
Requires:       python3-ironic = %{version}-%{release}
Provides:       group(ironic)
Provides:       user(ironic)
BuildArch:      noarch
BuildRequires:  qemu-img
BuildRequires:  systemd-rpm-macros
%{?systemd_requires}

%description
Ironic is an Incubated OpenStack project which aims to provision bare metal
machines instead of virtual machines, forked from the Nova Baremetal driver.
It is best thought of as a bare metal hypervisor API and a set of plugins
which interact with the bare metal hypervisors. By default, it will use
PXE and IPMI in concert to provision and turn on/off machines, but Ironic
also supports vendor-specific plugins which may implement additional functionality.

%package -n     python3-ironic
Summary:        OpenStack shared file system service (ironic) - Python module
Group:          Development/Languages/Python
Requires:       python3-Jinja2 >= 3.1.6
Requires:       python3-PyYAML >= 6.0.2
Requires:       python3-SQLAlchemy >= 2.0.0
Requires:       python3-WebOb >= 1.7.1
Requires:       python3-alembic >= 1.4.2
Requires:       python3-automaton >= 1.9.0
Requires:       python3-bcrypt >= 3.1.3
Requires:       python3-cheroot >= 10.0.1
Requires:       python3-cinderclient
Requires:       python3-construct >= 2.9.39
Requires:       python3-cotyledon >= 2.0.0
Requires:       python3-eventlet
Requires:       python3-futurist >= 3.2.0
Requires:       python3-glanceclient
Requires:       python3-httpx >= 0.24.0
Requires:       python3-jsonpatch >= 1.16
Requires:       python3-jsonschema >= 4.0.0
Requires:       python3-keystoneauth1 >= 5.17.0
Requires:       python3-keystonemiddleware >= 9.5.0
Requires:       python3-lark >= 1.2.2
Requires:       python3-microversion-parse >= 1.0.1
Requires:       python3-netaddr >= 0.9.0
Requires:       python3-openstacksdk >= 4.9.0
Requires:       python3-os-service-types >= 1.7.0
Requires:       python3-os-traits >= 0.4.0
Requires:       python3-oslo.concurrency >= 4.2.0
Requires:       python3-oslo.config >= 10.8.0
Requires:       python3-oslo.context >= 2.22.0
Requires:       python3-oslo.db >= 9.1.0
Requires:       python3-oslo.log >= 4.3.0
Requires:       python3-oslo.messaging >= 14.1.0
Requires:       python3-oslo.middleware >= 3.31.0
Requires:       python3-oslo.policy >= 6.0.0
Requires:       python3-oslo.serialization >= 2.25.0
Requires:       python3-oslo.service >= 4.5.0
Requires:       python3-oslo.upgradecheck >= 1.3.0
Requires:       python3-oslo.utils >= 10.2.0
Requires:       python3-oslo.versionedobjects >= 3.12.0
Requires:       python3-osprofiler >= 1.5.0
Requires:       python3-pbr >= 6.0.0
Requires:       python3-pecan >= 1.0.0
Requires:       python3-psutil >= 3.2.2
Requires:       python3-pycdlib >= 1.11.0
Requires:       python3-pyparsing >= 3.0.0
Requires:       python3-pysendfile
Requires:       python3-pytz
Requires:       python3-requests >= 2.18.0
Requires:       python3-rfc3986 >= 1.2.0
Requires:       python3-stevedore >= 5.6.0
Requires:       python3-sushy >= 5.14.0
Requires:       python3-swiftclient
Requires:       python3-tenacity >= 6.3.1
Requires:       python3-tooz >= 2.7.0
Requires:       python3-websockify >= 0.9.0
Requires:       python3-zeroconf >= 0.24.0

%description -n python3-ironic
This package contains the core code of OpenStack Ironic.

%package doc
Summary:        OpenStack bare metal provisioning service (ironic) - Documentation
Group:          Documentation/HTML
BuildRequires:  python3-Sphinx
BuildRequires:  python3-openstackdocstheme
BuildRequires:  python3-sphinxcontrib-apidoc
BuildRequires:  python3-sphinxcontrib-httpdomain
BuildRequires:  python3-sphinxcontrib-pecanwsme
BuildRequires:  python3-sphinxcontrib-seqdiag
BuildRequires:  python3-sphinxcontrib-svg2pdfconverter

%description doc
OpenStack bare metal provisioning service.
This package contains the Documentation.

%package api
Summary:        OpenStack Ironic - API
Group:          System/Management
Requires:       openstack-ironic = %{version}-%{release}

%description api
This package contains the OpenStack Ironic API Daemon.

%package conductor
Summary:        OpenStack Ironic - Conductor
Group:          System/Management
Requires:       openstack-ironic = %{version}-%{release}

%description conductor
This package contains the OpenStack Ironic Conductor Manager Daemon.

%prep
%autosetup -p1 -n ironic-%{version}
printf "\nironic/api/middleware/json_depth.py" >> ironic.egg-info/SOURCES.txt

%build
%py3_build

PYTHONPATH=. PBR_VERSION=%{version} sphinx-build --keep-going -b html doc/source doc/build/html
PYTHONPATH=. PBR_VERSION=%{version} sphinx-build --keep-going -b man doc/source doc/build/man
# remove the Sphinx-build leftovers
rm -rf doc/build/html/.{doctrees,buildinfo}
rm -rf doc/build/man/.{doctrees,buildinfo}

%install
%py3_install

### Setup directories
install -d -m 750 %{buildroot}%{_localstatedir}/{lib,log,cache}/ironic
install -d -m 755 %{buildroot}%{_sysconfdir}/ironic
install -d -m 755 %{buildroot}%{_sysconfdir}/ironic/ironic.conf.d/
install -d -m 700 %{buildroot}%{_localstatedir}/run/ironic

### Install configuration files
install -D -m 644 %{SOURCE3} %{buildroot}/%{_tmpfilesdir}/ironic.conf
install -p -D -m 640 %{SOURCE4} %{buildroot}%{_sysconfdir}/ironic/ironic.conf.d/010-ironic.conf
install -p -D -m 640 %{SOURCE5} %{buildroot}%{_sysconfdir}/ironic/README.config

### Install systemd service files
install -p -D -m 644 %{SOURCE6} %{buildroot}%{_unitdir}/%{name}-api.service
install -p -D -m 644 %{SOURCE7} %{buildroot}%{_unitdir}/%{name}-conductor.service

### Install logrotate
install -p -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/logrotate.d/openstack-ironic

rm -rf %{buildroot}%{_datadir}/ironic/vnc-container/

### man pages
mkdir -p %{buildroot}%{_mandir}/man1
install -p -D -m 644 doc/build/man/*.1 %{buildroot}%{_mandir}/man1/

%check
export LC_ALL=en_US.UTF-8
%{openstack_stestr_run}

%pre
%openstack_pre_user_group_create ironic ironic /sbin/nologin

%post
%tmpfiles_create %{_tmpfilesdir}/ironic.conf

%pre api
%service_add_pre %{name}-api.service

%post api
%service_add_post %{name}-api.service

%preun api
%service_del_preun %{name}-api.service

%postun api
%service_del_postun %{name}-api.service

%pre conductor
%service_add_pre %{name}-conductor.service

%post conductor
%service_add_post %{name}-conductor.service

%preun conductor
%service_del_preun %{name}-conductor.service

%postun conductor
%service_del_postun %{name}-conductor.service

%files
%doc README.rst
%license LICENSE
%dir %attr(0750, ironic, ironic) %{_localstatedir}/lib/ironic
%dir %attr(0750, ironic, ironic) %{_localstatedir}/cache/ironic
%dir %attr(0750, ironic, ironic) %{_localstatedir}/log/ironic
%{_tmpfilesdir}/ironic.conf
%dir %{_sysconfdir}/ironic
%dir %{_sysconfdir}/ironic/ironic.conf.d/
%{_sysconfdir}/ironic/README.config
%config(noreplace) %{_sysconfdir}/logrotate.d/openstack-ironic
%config(noreplace) %attr(0640, root, ironic) %{_sysconfdir}/ironic/ironic.conf.d/010-ironic.conf
%{_bindir}/ironic
%{_bindir}/ironic-manage
%{_bindir}/ironic-networking
%{_bindir}/ironic-novncproxy
%{_bindir}/ironic-pxe-filter
%{_bindir}/ironic-status
%{_bindir}/ironic-dbsync
%{_mandir}/man1/ironic.1%{?ext_man}

%files -n python3-ironic
%license LICENSE
%{python3_sitelib}/ironic/
%{python3_sitelib}/ironic-*.egg-info

%files doc
%license LICENSE
%doc doc/build/html

%files api
%license LICENSE
%{_unitdir}/%{name}-api.service
%{_bindir}/ironic-api

%files conductor
%license LICENSE
%{_unitdir}/%{name}-conductor.service
%{_bindir}/ironic-conductor

%changelog
