#
# spec file for package python-oslo.db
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


Name:           python-oslo.db
Version:        18.2.0
Release:        0
Summary:        OpenStack oslo.db library
License:        Apache-2.0
Group:          Development/Languages/Python
URL:            https://docs.openstack.org/oslo.db
Source0:        https://files.pythonhosted.org/packages/source/o/oslo-db/oslo_db-%{version}.tar.gz
BuildRequires:  %{python_module PyMySQL}
BuildRequires:  %{python_module aiosqlite}
BuildRequires:  %{python_module alembic}
BuildRequires:  %{python_module debtcollector}
BuildRequires:  %{python_module eventlet}
BuildRequires:  %{python_module fixtures}
BuildRequires:  %{python_module oslo.config}
BuildRequires:  %{python_module oslo.context}
BuildRequires:  %{python_module oslo.i18n}
BuildRequires:  %{python_module oslo.utils}
BuildRequires:  %{python_module oslotest}
BuildRequires:  %{python_module pbr >= 6.1.1}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module psycopg2}
BuildRequires:  %{python_module stestr}
BuildRequires:  %{python_module testresources}
BuildRequires:  %{python_module testscenarios}
BuildRequires:  %{python_module wheel}
BuildRequires:  openstack-macros
Requires:       python-PyMySQL >= 0.7.6
Requires:       python-SQLAlchemy >= 2.0.5
Requires:       python-alembic
Requires:       python-debtcollector
Requires:       python-oslo.config
Requires:       python-oslo.context
Requires:       python-oslo.i18n
Requires:       python-oslo.utils
Requires:       python-psycopg2 >= 2.8.0
Requires:       python-stevedore
Requires:       python-testresources >= 2.0.0
Requires:       python-testscenarios >= 0.4
BuildArch:      noarch
%python_subpackages

%description
The OpenStack Oslo database handling library. Provides database connectivity
to the different backends and helper utils.
* Documentation: https://docs.openstack.org/oslo.db/latest/
* Source: https://opendev.org/openstack/oslo.db/
* Bugs: https://bugs.launchpad.net/oslo.db

%package -n python3-oslo.db-doc
Summary:        Documentation for the Oslo database handling library
Group:          Documentation/HTML
BuildRequires:  python3-Sphinx
BuildRequires:  python3-openstackdocstheme
BuildRequires:  python3-sphinxcontrib-apidoc

%description -n python3-oslo.db-doc
Documentation for the Oslo database handling library.

%prep
%autosetup -p1 -n oslo_db-%{version}

%build
%pyproject_wheel

# generate html docs
PBR_VERSION=%{version} %sphinx_build -b html doc/source doc/build/html
# remove the sphinx-build leftovers
rm -rf doc/build/html/.{doctrees,buildinfo}

%install
%pyproject_install

%check
%{openstack_stestr_run}

%files %{python_files}
%license LICENSE
%doc README.rst
%{python_sitelib}/oslo_db
%{python_sitelib}/oslo_db-%{version}.dist-info

%files -n python3-oslo.db-doc
%license LICENSE
%doc doc/build/html

%changelog
