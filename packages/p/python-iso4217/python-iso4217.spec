#
# spec file for package python-iso4217
#
# Copyright (c) 2026 Bernhard M. Wiedemann
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

%{?sle15_python_module_pythons}
Name:           python-iso4217
Version:        1.16.20260101
Release:        0
Summary:        ISO 4217 currency data package for Python
License:        SUSE-Public-Domain
URL:            https://github.com/dahlia/iso4217
Source:         https://files.pythonhosted.org/packages/source/i/iso4217/iso4217-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  python-rpm-macros
BuildArch:      noarch
%python_subpackages

%description
This Python package contains the ISO 4217 currency code table, including
currency names, numeric codes and minor units.

%prep
%autosetup -n iso4217-%{version}

%build
export ISO4217_DOWNLOAD=0
%pyproject_wheel

%install
export ISO4217_DOWNLOAD=0
%pyproject_install

%check
%pytest iso4217/test.py

%files %{python_files}
%doc README.rst
%{python_sitelib}/iso4217
%{python_sitelib}/iso4217-%{version}.dist-info

%changelog
