#
# spec file for package python-elevate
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
Name:           python-elevate
Version:        0.1.3
Release:        0
Summary:        Python library for requesting root privileges
License:        MIT
URL:            https://github.com/barneygale/elevate
Source0:        https://files.pythonhosted.org/packages/source/e/elevate/elevate-%{version}.tar.gz
# The PyPI sdist omits the license file; upstream ships COPYING.txt (MIT) in the repo.
Source1:        https://raw.githubusercontent.com/barneygale/elevate/master/COPYING.txt
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
BuildArch:      noarch
%python_subpackages

%description
Python library for requesting root privileges.

%prep
%autosetup -p1 -n elevate-%{version}
cp %{SOURCE1} COPYING.txt

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%files %python_files
%license COPYING.txt
%doc README.rst
%{python_sitelib}/elevate
%{python_sitelib}/elevate-%{version}.dist-info

%changelog
