#
# spec file for package python-sphinx-ux-badges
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


Name:           python-sphinx-ux-badges
Version:        0.1.0a39
Release:        0
Summary:        Shared badge node and CSS for Sphinx autodoc extensions
License:        MIT
URL:            https://github.com/git-pull/gp-sphinx
Source:         https://files.pythonhosted.org/packages/source/s/sphinx-ux-badges/sphinx_ux_badges-%{version}.tar.gz
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module Sphinx >= 8.1}
# /SECTION
BuildRequires:  fdupes
Requires:       python-Sphinx >= 8.1
BuildArch:      noarch
%python_subpackages

%description
Shared badge node and CSS for Sphinx autodoc extensions in the gp-sphinx ecosystem.

Provides `BadgeNode`, HTML visitors, and builder helpers shared by
`sphinx-autodoc-api-style`, `sphinx-autodoc-pytest-fixtures`,
`sphinx-autodoc-sphinx`, `sphinx-autodoc-docutils`, and
`sphinx-autodoc-fastmcp`.

%prep
%autosetup -p1 -n sphinx_ux_badges-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%files %{python_files}
%{python_sitelib}/sphinx_ux_badges
%{python_sitelib}/sphinx_ux_badges-%{version}.dist-info

%changelog
