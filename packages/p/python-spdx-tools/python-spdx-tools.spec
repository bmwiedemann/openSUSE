#
# spec file for package python-spdx-tools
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


Name:           python-spdx-tools
Version:        0.8.5
Release:        0
Summary:        SPDX parser and tools
License:        Apache-2.0
URL:            https://github.com/spdx/tools-python
Source:         https://files.pythonhosted.org/packages/source/s/spdx-tools/spdx_tools-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 61.2}
BuildRequires:  %{python_module setuptools_scm >= 3.4.3}
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module beartype}
BuildRequires:  %{python_module PyYAML}
BuildRequires:  %{python_module click}
BuildRequires:  %{python_module license-expression}
BuildRequires:  %{python_module ply}
BuildRequires:  %{python_module pyshacl}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module rdflib}
BuildRequires:  %{python_module semantic_version}
BuildRequires:  %{python_module tzdata}
BuildRequires:  %{python_module uritools}
BuildRequires:  %{python_module xmltodict}
# /SECTION
BuildRequires:  fdupes
Requires:       python-PyYAML
Requires:       python-beartype
Requires:       python-click
Requires:       python-license-expression
Requires:       python-ply
Requires:       python-rdflib
Requires:       python-semantic_version
Requires:       python-uritools
Requires:       python-xmltodict
Suggests:       python-networkx
Suggests:       python-pygraphviz
Suggests:       python-pyshacl
Requires(post): update-alternatives
Requires(postun): update-alternatives
BuildArch:      noarch
%python_subpackages

%description
A Python library and command-line toolset for creating, parsing,
converting, and validating Software Package Data Exchange (SPDX)
documents. It provides full support for SPDX 2.2 and 2.3 across
Tag/Value, RDF, JSON, YAML, and XML formats, as well as experimental
support for generating and serializing SPDX 3.0 documents to JSON-LD.

%prep
%autosetup -p1 -n spdx_tools-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/pyspdxtools3
%python_clone -a %{buildroot}%{_bindir}/pyspdxtools
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%pytest

%post
%python_install_alternative pyspdxtools3 pyspdxtools

%postun
%python_uninstall_alternative pyspdxtools3

%files %{python_files}
%license LICENSE
%python_alternative %{_bindir}/pyspdxtools3
%python_alternative %{_bindir}/pyspdxtools
%{python_sitelib}/spdx_tools
%{python_sitelib}/spdx_tools-%{version}.dist-info

%changelog
