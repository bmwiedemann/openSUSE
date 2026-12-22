#
# spec file for package python-pgspecial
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
Name:           python-pgspecial
Version:        2.3.0
Release:        0
Summary:        Meta-commands handler for Postgres Database
License:        BSD-3-Clause
URL:            https://github.com/dbcli/pgspecial
# 2.3.0 is not on PyPI, use the GitHub release
Source:         https://github.com/dbcli/pgspecial/archive/refs/tags/v%{version}.tar.gz#/pgspecial-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.9}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 64.0}
BuildRequires:  %{python_module setuptools_scm >= 8}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module click >= 4.1}
BuildRequires:  %{python_module configobj >= 5.0.6}
BuildRequires:  %{python_module psycopg >= 3.0.10}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module sqlparse >= 0.1.19}
# /SECTION
Requires:       python-click >= 4.1
Requires:       python-psycopg >= 3.0.10
Requires:       python-sqlparse >= 0.1.19
BuildArch:      noarch
%python_subpackages

%description
Provides an API to execute meta-commands (AKA "special", or "backslash
commands") on PostgreSQL, such as \d, \dt or \l. It is used by pgcli.

%prep
%autosetup -p1 -n pgspecial-%{version}

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# tests that need a running PostgreSQL server are skipped automatically
%pytest tests

%files %{python_files}
%license License.txt
%doc README.rst changelog.rst
%{python_sitelib}/pgspecial
%{python_sitelib}/pgspecial-%{version}.dist-info

%changelog
