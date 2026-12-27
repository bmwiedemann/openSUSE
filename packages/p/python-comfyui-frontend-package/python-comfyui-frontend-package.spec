#
# spec file for package python-comfyui-frontend-package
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

Name:           python-comfyui-frontend-package
Version:        1.62.4
Release:        0
Summary:        Official ComfyUI frontend as a Python package
# Legal-Review-Notice: tarball ships no LICENSE file; upstream
# Comfy-Org/ComfyUI_frontend declares GPL-3.0-only in package.json
# - tarball rebuilt from the 1.62.4 PyPI wheel plus setup.py,
#   README.md and MANIFEST.in from upstream tag v1.62.4
License:        GPL-3.0-only
# The static/ tree is a prebuilt browser bundle and vendors DOMPurify
# (catalog ^3.4.17 at the upstream tag; check its advisories on every
# bump -- they do not show up as ComfyUI_frontend CVEs).
URL:            https://github.com/Comfy-Org/ComfyUI_frontend
Source0:        comfyui_frontend_package-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 61}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
BuildArch:      noarch
%python_subpackages

%description
Official ComfyUI frontend static assets (HTML, JavaScript, CSS and
related files) shipped as a Python package for installation next to
the ComfyUI backend.

%prep
%autosetup -p1 -n comfyui_frontend_package-%{version}

%build
# setup.py reads the release from this env var (else 0.1.0)
export COMFYUI_FRONTEND_VERSION=%{version}
%pyproject_wheel

%install
%pyproject_install
%python_expand $python -m compileall -q -f -o 0 -o 1 --invalidation-mode unchecked-hash %{buildroot}%{$python_sitelib}/comfyui_frontend_package
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} $python -B -c "import comfyui_frontend_package"

%files %{python_files}
%doc README.md
%{python_sitelib}/comfyui_frontend_package
%{python_sitelib}/comfyui_frontend_package-%{version}.dist-info

%changelog
