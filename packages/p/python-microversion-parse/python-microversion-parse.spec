#
# spec file for package python-microversion-parse
#
# Copyright (c) 2025 SUSE LLC and contributors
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


Name:           python-microversion-parse
Version:        2.0.0
Release:        0
Summary:        OpenStack microversion header parser
License:        Apache-2.0
Group:          Development/Languages/Python
URL:            https://www.openstack.org/
Source0:        https://files.pythonhosted.org/packages/source/m/microversion-parse/microversion_parse-%{version}.tar.gz
BuildRequires:  %{python_module WebOb}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module stestr}
BuildRequires:  %{python_module testtools}
BuildRequires:  %{python_module wheel}
BuildRequires:  openstack-macros
BuildArch:      noarch
%python_subpackages

%description
A simple parser for OpenStack microversion headers.

%package -n python3-microversion-parse-doc
Summary:        Documentation for OpenStack Microversion headers
BuildRequires:  python3-Sphinx
BuildRequires:  python3-openstackdocstheme

%description -n python3-microversion-parse-doc
This package contains thedocumentation for OpenStack microversion
headers parsing library.

%prep
%autosetup -n microversion_parse-%{version}

%build
%pyproject_wheel

# generate html docs
PBR_VERSION=%{version} sphinx-build -b html doc/source doc/build/html
# remove the sphinx-build leftovers
rm -rf doc/build/html/.{doctrees,buildinfo}

%install
%pyproject_install

%check
# requires gabbi
rm -v microversion_parse/tests/test_middleware.py
%{openstack_stestr_run}

%files %{python_files}
%license LICENSE
%doc README.rst
%{python_sitelib}/microversion_parse
%{python_sitelib}/microversion_parse-%{version}.dist-info

%files -n python3-microversion-parse-doc
%license LICENSE
%doc doc/build/html

%changelog
