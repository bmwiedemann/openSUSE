#
# spec file for package python-meson-python
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2024 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "test"
%define psuffix -test
%bcond_without test
%else
%define psuffix %{nil}
%bcond_with test
%endif

%{?sle15_python_module_pythons}
Name:           python-meson-python%{psuffix}
Version:        0.21.1
Release:        0
Summary:        Meson Python build backend (PEP 517)
License:        MIT
URL:            https://github.com/mesonbuild/meson-python
Source0:        https://files.pythonhosted.org/packages/source/m/meson_python/meson_python-%{version}.tar.gz
# PATCH-FEATURE-OPENSUSE mesonpy-trim-deps.patch code@bnavigator.de
Patch11:        mesonpy-trim-deps.patch
# PATCH-FEATURE-OPENSUSE mesonpy-reproducible.patch gh#openSUSE/python-rpm-macros#182
Patch12:        mesonpy-reproducible.patch
BuildRequires:  %{python_module base >= 3.9}
BuildRequires:  %{python_module packaging >= 23.2}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pyproject-metadata >= 0.9.0}
BuildRequires:  fdupes
BuildRequires:  meson >= 1.2.3
BuildRequires:  ninja
BuildRequires:  python-rpm-macros
Requires:       python-packaging >= 23.2
Requires:       python-pyproject-metadata >= 0.9.0
BuildArch:      noarch
%if 0%{?python_version_nodots} >= 312
Requires:       meson >= 1.2.3
%else
Requires:       meson >= 0.64.0
%endif
%if %{with test}
# SECTION test
BuildRequires:  %{python_module meson-python = %{version}}
BuildRequires:  %{python_module Cython}
BuildRequires:  %{python_module GitPython}
BuildRequires:  %{python_module build}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pytest-mock}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module wheel}
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  patchelf
# /SECTION
%endif
%python_subpackages

%description
meson-python is a Python build backend built on top of the Meson build system.
It enables using Meson for the configuration and build steps of Python packages.
meson-python is best suited for building Python packages containing extension
modules implemented in languages such as C, C++, Cython, Fortran, Pythran, or Rust.

%prep
%autosetup -p1 -n meson_python-%{version}

%build
%if !%{with test}
%pyproject_wheel

%endif

%install
%if !%{with test}
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%endif

%check
%if %{with test}
# the test suite fails with SOURCE_DATE_EPOCH set
unset SOURCE_DATE_EPOCH
# test suite path issues
donttest="test_vendored_meson"
%{python_expand # clear test builds
find tests -name build -type d -prune -print -exec rm -r {} +
$python -m pytest -v -k "not ($donttest)"
}

%endif

%if !%{with test}
%files %{python_files}
%license LICENSE
%doc README.rst
%{python_sitelib}/mesonpy
%{python_sitelib}/meson_python-%{version}.dist-info

%endif

%changelog
