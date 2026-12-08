#
# spec file for package python-python-sbom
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


Name:           python-python-sbom
Version:        0.5.0
Release:        0
Summary:        SBOMs for Python distributions: write PEP 770 CycloneDX SBOMs into wheels
License:        MIT
URL:            https://github.com/tox-dev/python-sbom
Source:         https://files.pythonhosted.org/packages/source/p/python-sbom/python_sbom-%{version}.tar.gz
BuildRequires:  %{python_module hatch-fancy-pypi-readme >= 25.1}
BuildRequires:  %{python_module hatch-vcs >= 0.5}
BuildRequires:  %{python_module hatchling >= 1.32.4}
BuildRequires:  %{python_module installer >= 1.1}
BuildRequires:  %{python_module packageurl-python >= 0.11.1}
BuildRequires:  %{python_module packaging >= 26.3}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module zipremove >= 0.10}
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module flit-core >= 3.12}
BuildRequires:  %{python_module jsonschema-rs >= 0.60.3}
BuildRequires:  %{python_module license-expression >= 30}
BuildRequires:  %{python_module pdm-backend >= 2.4}
BuildRequires:  %{python_module pytest-mock >= 3.3}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module setuptools >= 77}
BuildRequires:  %{python_module spdx-tools >= 0.8.5}
BuildRequires:  git-core
# /SECTION
BuildRequires:  fdupes
Requires:       python-installer >= 1.1
Requires:       python-packageurl-python >= 0.11.1
Requires:       python-packaging >= 26.3
Requires:       python-zipremove >= 0.10
Suggests:       python-hatchling >= 1.28
Suggests:       python-pdm-backend >= 2.4
Suggests:       python-setuptools >= 77
Suggests:       python-jsonschema-rs >= 0.60.3
Suggests:       python-license-expression >= 30
Suggests:       python-spdx-tools >= 0.8.5
Requires(post): update-alternatives
Requires(postun): update-alternatives
BuildArch:      noarch
%python_subpackages

%description
Software bills of materials (SBOMs) for Python distributions. python-sbom
writes a CycloneDX SBOM into every wheel you build, where PEP 770 tells
installers to keep it. The SBOM records your project, the runtime
dependencies it declares, any wheels it bundles, and the build toolchain,
and a rebuild with the same inputs reproduces it byte for byte.

%prep
%autosetup -p1 -n python_sbom-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/python-sbom
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# test_console_script looks for python-sbom in Path(sys.executable).parent
%pytest --ignore tests/examples -k "not test_console_script"

%post
%python_install_alternative python-sbom

%postun
%python_uninstall_alternative python-sbom

%files %{python_files}
%license LICENSE
%doc README.md
%python_alternative %{_bindir}/python-sbom
%{python_sitelib}/python_sbom
%{python_sitelib}/python_sbom-%{version}.dist-info

%changelog
