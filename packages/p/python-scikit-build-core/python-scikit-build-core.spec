#
# spec file for package python-scikit-build-core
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


%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "test"
%define psuffix -test
%bcond_without test
%else
%define psuffix %{nil}
%bcond_with test
%endif
%bcond_without libalternatives
%{?sle15_python_module_pythons}
Name:           python-scikit-build-core%{psuffix}
Version:        1.2.1
Release:        0
Summary:        Build backend for CMake based projects
License:        Apache-2.0
URL:            https://github.com/scikit-build/scikit-build-core
Source0:        https://files.pythonhosted.org/packages/source/s/scikit_build_core/scikit_build_core-%{version}.tar.gz
Source99:       python-scikit-build-core-rpmlintrc
# PATCH-FEATURE-OPENSUSE scikit-build-core-offline-wheelhouse.patch provide the testing wheels without runtime download code@bnavigator.de
Patch0:         scikit-build-core-offline-wheelhouse.patch
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module hatch-vcs >= 0.4}
BuildRequires:  %{python_module hatchling >= 1.24}
BuildRequires:  %{python_module packaging >= 23.2}
BuildRequires:  %{python_module pip}
BuildRequires:  alts
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       alts
Requires:       cmake
Requires:       python-packaging >= 23.2
Requires:       python-pathspec >= 0.12
Recommends:     ninja
Recommends:     python-rich
Provides:       python-scikit-build-core-pyproject = %{version}-%{release}
Provides:       python-scikit_build_core = %{version}-%{release}
Obsoletes:      python-scikit-build-core-pyproject <= 0.11.6
%if %{with test}
BuildRequires:  %{python_module build >= 0.8}
BuildRequires:  %{python_module cattrs >= 22.2.0}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module distlib >= 0.3.5}
BuildRequires:  %{python_module pybind11-devel >= 2.11}
BuildRequires:  %{python_module pytest >= 7.2}
BuildRequires:  %{python_module pytest-subprocess >= 1.5.0}
BuildRequires:  %{python_module pytest-xdist >= 3.1}
BuildRequires:  %{python_module rich}
BuildRequires:  %{python_module scikit-build-core-wheels = %{version}}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module virtualenv >= 20.20}
BuildRequires:  %{python_module wheel}
BuildRequires:  gcc-c++
# /SECTION
%endif
BuildArch:      noarch
%python_subpackages

%description
Python CMake adaptor and Python API for plugins

Features over classic Scikit-build:
  - Better warnings, errors, and logging
  - No warning about unused variables
  - Automatically adds Ninja and/or CMake only as required
  - No dependency on setuptools, distutils, or wheel in build mode.
  - Powerful config system, including config options support in build mode.
  - Automatic inclusion of site-packages in CMAKE_PREFIX_PATH
  - FindPython is backported if running on CMake < 3.24 (included via hatchling in a submodule, configurable)
  - Limited API / Stable ABI and pythonless tags supported via config option
  - No slow generator search, ninja/make or MSVC used by default, respects CMAKE_GENERATOR
  - SDists are reproducible by default (UNIX, Python 3.9+)

%package wheels
Summary:        The scikit_build_core[wheels] extra
Requires:       ninja
Requires:       python-scikit-build-core = %{version}
Provides:       python-scikit_build_core-pyproject = %{version}-%{release}

%description wheels
Python CMake adaptor and Python API for plugins: The extra requirement to build PEP518 wheels and sdists.
Note that on openSUSE, this requirement still uses the system cmake and does not need the python package.

%prep
%autosetup -p1 -n scikit_build_core-%{version}

%build
%pyproject_wheel

%install
%if !%{with test}
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}
%python_clone -a %{buildroot}%{_bindir}/scikit-build
%python_clone -a %{buildroot}%{_bindir}/scikit-build-core
%python_group_libalternatives scikit-build scikit-build-core
%endif

%check
%if %{with test}
# A writable temp dir is required for some tests
mkdir ./tmp
export PYTEST_DEBUG_TEMPROOT=./tmp
# no wheel dependencies for isolated build provided
donttestmark="isolated"
# different hash due to different build environment:
donttest="test_pep517_sdist_hash or test_pep518_sdist"
%pytest -n auto -m "not ($donttestmark)" -k "not ($donttest)"
%endif

%if !%{with test}
%pre
%python_libalternatives_reset_alternative scikit-build
%python_libalternatives_reset_alternative scikit-build-core

%files %{python_files}
%license LICENSE
%doc README.md
%python_alternative %{_bindir}/scikit-build
%python_alternative %{_bindir}/scikit-build-core
%{python_sitelib}/scikit_build_core
%{python_sitelib}/scikit_build_core-%{version}.dist-info

%files %{python_files wheels}
%license LICENSE
%doc README.md
%endif

%changelog
