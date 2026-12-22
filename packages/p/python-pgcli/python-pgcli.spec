#
# spec file for package python-pgcli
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


%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
%{?sle15_python_module_pythons}
Name:           python-pgcli
Version:        4.7.1
Release:        0
Summary:        CLI for Postgres Database with auto-completion and syntax highlighting
License:        BSD-3-Clause
URL:            https://www.pgcli.com
Source:         https://files.pythonhosted.org/packages/source/p/pgcli/pgcli-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 64.0}
BuildRequires:  %{python_module setuptools_scm >= 8}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION runtime requirements for tests
BuildRequires:  %{python_module Pygments >= 2.0}
BuildRequires:  %{python_module cli-helpers >= 2.4.0}
BuildRequires:  %{python_module click >= 4.1}
BuildRequires:  %{python_module configobj >= 5.0.6}
BuildRequires:  %{python_module pgspecial >= 2.0.0}
BuildRequires:  %{python_module prompt_toolkit >= 2.0.6}
BuildRequires:  %{python_module psycopg >= 3.0.14}
BuildRequires:  %{python_module setproctitle >= 1.1.9}
BuildRequires:  %{python_module sqlparse >= 0.3.0}
BuildRequires:  %{python_module tzlocal >= 5.2}
# /SECTION
# SECTION test requirements
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module sshtunnel >= 0.4.0}
# /SECTION
Requires:       python-Pygments >= 2.0
Requires:       python-cli-helpers >= 2.4.0
Requires:       python-click >= 4.1
Requires:       python-configobj >= 5.0.6
Requires:       python-pgspecial >= 2.0.0
Requires:       python-prompt_toolkit >= 2.0.6
Requires:       python-psycopg >= 3.0.14
Requires:       python-setproctitle >= 1.1.9
Requires:       python-sqlparse >= 0.3.0
Requires:       python-tzlocal >= 5.2
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
Suggests:       python-keyring >= 12.2.0
Suggests:       python-sshtunnel >= 0.4.0
BuildArch:      noarch
%python_subpackages

%description
pgcli is a command line interface for PostgreSQL with auto-completion
and syntax highlighting.

%prep
%autosetup -p1 -n pgcli-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/pgcli
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# tests that need a running PostgreSQL server are skipped automatically
%pytest tests

%post
%python_install_alternative pgcli

%postun
%python_uninstall_alternative pgcli

%files %{python_files}
%license LICENSE.txt
%doc AUTHORS README.rst changelog.rst
%python_alternative %{_bindir}/pgcli
%{python_sitelib}/pgcli
%{python_sitelib}/pgcli-%{version}.dist-info

%changelog
