#
# spec file for package python-pyhanko-eoi-plugin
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
Name:           python-pyhanko-eoi-plugin
Version:        0.1.3+git20251006.832b0ad
Release:        0
Summary:        Plugin for pyHanko to sign PDFs with a Slovenian eOI card
License:        MIT
URL:            https://github.com/msetina/pyhanko-eoi-plugin
# git snapshot, see _service: no upstream git tags, PyPI only has 0.1.1
Source:         pyhanko-eoi-plugin-%{version}.tar
Source1:        README.SUSE
# Source generated from git commit 832b0ad195372a9f2cc98c47399adaee1492cd01
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 67.4}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module pyHanko >= 0.31.0}
BuildRequires:  %{python_module pyhanko-cli >= 0.2.0}
BuildRequires:  %{python_module python-pkcs11 >= 0.9.5}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module PyYAML}
# /SECTION
Requires:       python-pyHanko >= 0.31.0
Requires:       python-pyhanko-cli >= 0.2.0
Requires:       python-python-pkcs11 >= 0.9.5
BuildArch:      noarch
%python_subpackages

%description
A pyHanko CLI plugin that adds an "eoi" signing subcommand for PDF
documents signed with a Slovenian electronic identity card (eOI) through
the OpenSC PKCS#11 module.

%prep
%autosetup -n pyhanko-eoi-plugin-%{version}
cp %{SOURCE1} README.SUSE

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%pytest

%files %{python_files}
%doc README.rst README.SUSE
%license LICENSE
%{python_sitelib}/pyhanko_eoi
# the Python version (0.1.3) lacks the +git suffix
%{python_sitelib}/pyhanko_eoi_plugin-*.dist-info

%changelog
