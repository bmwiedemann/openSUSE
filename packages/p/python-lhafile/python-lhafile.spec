#
# spec file for package python-lhafile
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
Name:           python-lhafile
Version:        0.4.1
Release:        0
Summary:        LHA archive support for Python
License:        BSD-3-Clause
Group:          Development/Languages/Python
URL:            https://github.com/FrodeSolheim/python-lhafile/
Source:         https://github.com/FrodeSolheim/python-lhafile/archive/refs/tags/v%{version}.tar.gz#/lhafile-%{version}.tar.gz
## SECTION test requirements
BuildRequires:  %{python_module pytest}
## /SECTION
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
%python_subpackages

%description
Lhafile is a python C extension to extract lha files (.lzh).
The interface is similar to the zipfile module in the regular
Python distribution.

%prep
%autosetup

%build
export CFLAGS="%{optflags}"
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
%pytest_arch

%files %{python_files}
%license COPYING.txt
%doc README.md
%{python_sitearch}/lhafile
%{python_sitearch}/lzhlib.*
%{python_sitearch}/lhafile-%{version}.dist-info

%changelog
