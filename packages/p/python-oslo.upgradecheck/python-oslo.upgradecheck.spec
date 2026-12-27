#
# spec file for package python-oslo.upgradecheck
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


Name:           python-oslo.upgradecheck
Version:        2.8.0
Release:        0
Summary:        Common code for writing OpenStack upgrade checks
License:        Apache-2.0
Group:          Development/Languages/Python
URL:            https://docs.openstack.org/oslo.upgradecheck
Source0:        https://files.pythonhosted.org/packages/source/o/oslo_upgradecheck/oslo_upgradecheck-%{version}.tar.gz
BuildRequires:  %{python_module Babel}
BuildRequires:  %{python_module PrettyTable}
BuildRequires:  %{python_module oslo.config}
BuildRequires:  %{python_module oslo.i18n}
BuildRequires:  %{python_module oslo.policy}
BuildRequires:  %{python_module oslo.serialization}
BuildRequires:  %{python_module oslo.utils}
BuildRequires:  %{python_module oslotest}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module stestr}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  openstack-macros
Requires:       python-Babel
Requires:       python-PrettyTable
Requires:       python-oslo.config
Requires:       python-oslo.i18n
Requires:       python-oslo.policy
Requires:       python-oslo.utils
BuildArch:      noarch
%python_subpackages

%description
This project contains the common code necessary for writing upgrade checks
in OpenStack projects. It includes a module (oslo_upgradecheck.upgradecheck)
for the common code as well as an example (oslo_upgradecheck.__main__) of
integrating that code into a project.

%package -n python-oslo.upgradecheck-doc
Summary:        Common code for writing OpenStack upgrade checks
BuildRequires:  python3-Sphinx
BuildRequires:  python3-openstackdocstheme

%description -n python-oslo.upgradecheck-doc
Documentation for the oslo.upgradecheck library.

%prep
%autosetup -p1 -n oslo_upgradecheck-%{version}

%build
%pyproject_wheel

PBR_VERSION=%{version} %{sphinx_build} -b html doc/source doc/build/html
# remove the sphinx-build leftovers
rm -rf doc/build/html/.{doctrees,buildinfo}
%fdupes doc/build/html/

%install
%pyproject_install

%check
export PYTHONPATH=`pwd`
%{openstack_stestr_run}

%files %{python_files}
%license LICENSE
%{python_sitelib}/oslo_upgradecheck
%{python_sitelib}/oslo_upgradecheck-%{version}.dist-info

%files -n python-oslo.upgradecheck-doc
%doc doc/build/html README.rst
%license LICENSE

%changelog
