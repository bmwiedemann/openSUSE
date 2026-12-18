#
# spec file for package python-asyncclick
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
Name:           python-asyncclick
Version:        8.4.2.1
Release:        0
Summary:        A wrapper around optparse for command line utilities
License:        BSD-3-Clause
URL:            https://github.com/python-trio/asyncclick
Source:         https://files.pythonhosted.org/packages/source/a/asyncclick/asyncclick-%{version}.tar.gz
# PATCH-FIX-UPSTREAM gh#pallets/click#3597
Patch0:         support-pytest-9.1.patch
BuildRequires:  %{python_module base >= 3.11}
BuildRequires:  %{python_module flit-core >= 3.11}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test
BuildRequires:  %{python_module anyio}
BuildRequires:  %{python_module click}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module trio}
BuildRequires:  less
# /SECTION
BuildArch:      noarch
%python_subpackages

%description
AsyncClick ist a fork of Click that works well with trio or asyncio.

Click is a Python package for creating command line interfaces
in a composable way with as little code as necessary.  It's the "Command
Line Interface Creation Kit". It is configurable, and comes with
defaults out of the box.

%prep
%autosetup -p1 -n asyncclick-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
export LANG=en_US.UTF-8
%pytest -rsfE

%files %{python_files}
%license LICENSE.txt
%doc README.md
%{python_sitelib}/asyncclick
%{python_sitelib}/asyncclick-%{version}.dist-info/

%changelog
