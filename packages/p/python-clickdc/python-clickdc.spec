#
# spec file for package python-clickdc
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
Name:           python-clickdc
Version:        0.1.1
Release:        0
Summary:        Define click command line arguments using Python dataclasses
License:        MIT
URL:            https://github.com/Kamilcuk/clickdc
Source:         https://github.com/Kamilcuk/clickdc/archive/refs/tags/%{version}.tar.gz#/clickdc-%{version}.tar.gz
# PATCH-FIX-UPSTREAM https://github.com/Kamilcuk/clickdc/commit/906faf8dfc -- fix tests with click >= 8.2
Patch0:         python-clickdc-click-8.2.patch
BuildRequires:  %{python_module base >= 3.7}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 41}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module click}
BuildRequires:  %{python_module pydantic}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module typing_extensions}
# /SECTION
Requires:       python-click
Requires:       python-typing_extensions
BuildArch:      noarch
%python_subpackages

%description
clickdc lets you define the options and arguments of a click command
as the fields of a Python dataclass, so that the parsed command line
is available as one typed object.

%prep
%autosetup -p1 -n clickdc-%{version}
# upstream reads the version from git tags, the tarball has none
sed -i 's/^dynamic = \["version", /version = "%{version}"\ndynamic = [/' pyproject.toml

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# tests/test_typing.py needs pyright, which is not packaged
%pytest tests/test.py

%files %{python_files}
%license LICENSE
%doc README.md
%{python_sitelib}/clickdc.py
%pycache_only %{python_sitelib}/__pycache__/clickdc.*
%{python_sitelib}/clickdc-%{version}.dist-info

%changelog
