#
# spec file for package python-pyroute2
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


%{?!python_module:%define python_module() python-%{**} python3-%{**}}
Name:           python-pyroute2
Version:        0.9.8
Release:        0
Summary:        Python Netlink library
License:        Apache-2.0 OR GPL-2.0-or-later
URL:            https://pyroute2.org/
Source:         https://github.com/svinota/pyroute2/archive/refs/tags/%{version}.tar.gz#/pyroute2-%{version}.tar.gz
BuildRequires:  %{python_module eventlet}
BuildRequires:  %{python_module nox}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest-asyncio}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module sqlite3}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires(post): update-alternatives
Requires(postun): update-alternatives
BuildArch:      noarch
Provides:       python-pyroute2.core = %{version}
Obsoletes:      python-pyroute2.core < %{version}
Provides:       python-pyroute2.ethtool = %{version}
Obsoletes:      python-pyroute2.ethtool < %{version}
Provides:       python-pyroute2.ipdb = %{version}
Obsoletes:      python-pyroute2.ipdb < %{version}
Provides:       python-pyroute2.ipset = %{version}
Obsoletes:      python-pyroute2.ipset < %{version}
Provides:       python-pyroute2.ndb = %{version}
Obsoletes:      python-pyroute2.ndb < %{version}
Provides:       python-pyroute2.nftables = %{version}
Obsoletes:      python-pyroute2.nftables < %{version}
Provides:       python-pyroute2.nslink = %{version}
Obsoletes:      python-pyroute2.nslink < %{version}
%python_subpackages

%description
Pyroute2 is a pure Python netlink library. It requires only Python stdlib, no
3rd party libraries. The library was started as an RTNL protocol
implementation, so the name is pyroute2, but now it supports many netlink
protocols. Some supported netlink families and protocols:

  * rtnl, network settings --- addresses, routes, traffic controls
  * nfnetlink --- netfilter API: ipset, nftables, ...
  * ipq --- simplest userspace packet filtering, iptables QUEUE target
  * devlink --- manage and monitor devlink-enabled hardware
  * generic --- generic netlink families
  * nl80211 --- wireless functions API (basic support)
  * taskstats --- extended process statistics
  * acpi_events --- ACPI events monitoring
  * thermal_events --- thermal events monitoring
  * VFS_DQUOT --- disk quota events monitoring

%prep
%autosetup -n pyroute2-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%python_clone -a %{buildroot}%{_bindir}/dhcp-server-detector
%python_clone -a %{buildroot}%{_bindir}/pyroute2-decoder
%python_clone -a %{buildroot}%{_bindir}/pyroute2-dhcp-client
%python_clone -a %{buildroot}%{_bindir}/pyroute2-test-platform
%python_clone -a %{buildroot}%{_bindir}/ss2

%check
## Restrict pytest to test_unit and ignore files requiring non-standard test runners or missing assets
#%%{python_expand pytest-%{$python_bin_suffix} tests/test_unit \
#    --ignore=tests/test_unit/test_frozen.py \
#    --ignore=tests/test_unit/test_iproute_match/test_match.py \
#    -o "pythonpath=."
#}
#

%files %{python_files}
%license LICENSE LICENSE.Apache-2.0 LICENSE.GPL-2.0-or-later
%doc README.rst CHANGELOG.rst
%python_alternative %{_bindir}/dhcp-server-detector
%python_alternative %{_bindir}/pyroute2-decoder
%python_alternative %{_bindir}/pyroute2-dhcp-client
%python_alternative %{_bindir}/pyroute2-test-platform
%python_alternative %{_bindir}/ss2
%{python_sitelib}/pyroute2*

%changelog
