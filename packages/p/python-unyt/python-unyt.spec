#
# spec file for package python-unyt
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


%{?sle15_python_module_pythons}
Name:           python-unyt
Version:        3.1.0
Release:        0
Summary:        A package for handling numpy arrays with units
License:        BSD-3-Clause
URL:            https://github.com/yt-project/unyt
Source:         https://files.pythonhosted.org/packages/source/u/unyt/unyt-%{version}.tar.gz
# PATCH-FIX-UPSTREAM unyt-pr637-numpy25-dtype.patch gh#yt-project/unyt#637 cr52@protonmail.com -- avoid deprecation warnings from numpy 2.5 when updating an array's dtype in place
Patch0:         unyt-pr637-numpy25-dtype.patch
# PATCH-FIX-UPSTREAM unyt-pr669-numpy25-fix.patch gh#yt-project/unyt#669 cr52@protonmail.com -- ignore deprecation warnings from numpy.fix in CI
Patch1:         unyt-pr669-numpy25-fix.patch
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module flit-core >= 3.11}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test
BuildRequires:  %{python_module dask-array}
BuildRequires:  %{python_module dask-diagnostics}
BuildRequires:  %{python_module numpy >= 1.21.3 with %python-numpy < 3}
BuildRequires:  %{python_module packaging >= 20.9}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module sympy >= 1.9}
# /SECTION
Requires:       (python-numpy >= 1.21.3 with python-numpy < 3)
Requires:       python-packaging > 20.9
Requires:       python-sympy >= 1.9
BuildArch:      noarch
%python_subpackages

%description
A package for handling numpy arrays with units.

Often writing code that deals with data that has units can be confusing. A
function might return an array but at least with plain NumPy arrays, there is no
way to easily tell what the units of the data are without somehow knowing *a
priori*.

%prep
%autosetup -p1 -n unyt-%{version}
sed -i 's/--color=yes//' pyproject.toml

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand rm %{buildroot}%{$python_sitelib}/unyt/.DS_Store
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%pytest

%files %{python_files}
%doc *.rst
%license LICENSE
%{python_sitelib}/unyt
%{python_sitelib}/unyt-%{version}.dist-info

%changelog
