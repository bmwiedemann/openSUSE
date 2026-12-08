#
# spec file for package python-pook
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
# requires python-aiohttp
%{?sle15_python_module_pythons}
Name:           python-pook%{?psuffix}
Version:        2.2.0
Release:        0
Summary:        HTTP traffic mocking and expectations
License:        MIT
URL:            https://github.com/h2non/pook
Source:         https://github.com/h2non/pook/archive/refs/tags/v%{version}.tar.gz#/pook-%{version}.tar.gz
# PATCH-FIX-UPSTREAM fix_tests.patch bugno mcepl@suse.com
# substitute missing get_original method in unittest.mock
Patch0:         fix_tests.patch
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-furl >= 0.5.6
Requires:       python-jsonschema >= 2.5.1
Requires:       python-xmltodict >= 0.11.0
BuildArch:      noarch
%if %{with test}
# SECTION test requirements
BuildRequires:  %{python_module aiohttp >= 3.10}
BuildRequires:  %{python_module async-timeout >= 4.0}
BuildRequires:  %{python_module falcon >= 4.0}
BuildRequires:  %{python_module furl >= 0.5.6}
BuildRequires:  %{python_module httpx >= 0.26}
BuildRequires:  %{python_module httpx2 >= 2.12}
BuildRequires:  %{python_module jsonschema >= 2.5.1}
BuildRequires:  %{python_module mocket >= 3.15.0}
BuildRequires:  %{python_module pook = %{version}}
BuildRequires:  %{python_module pytest >= 8.3}
BuildRequires:  %{python_module pytest-asyncio >= 1.3.0}
BuildRequires:  %{python_module pytest-pook >= 0.1.0b0}
BuildRequires:  %{python_module requests >= 2.20.0}
BuildRequires:  %{python_module urllib3 >= 2.2}
BuildRequires:  %{python_module xmltodict >= 0.11.0}
# /SECTION
%endif
%python_subpackages

%description
HTTP traffic mocking and expectations.

%prep
%autosetup -p1 -n pook-%{version}
rm -f setup.cfg pytest.ini tox.ini

# Assist unittest on Python 2
touch tests/__init__.py

%build
%if !%{with test}
%pyproject_wheel
%endif

%install
%if !%{with test}
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}
%endif

%if %{with test}
%check
export PYTHONDONTWRITEBYTECODE=1
%{python_expand  #
$python -m pytest -v tests/unit
$python -m pytest -v tests/integration/engines/pytest_suite.py
export PYTHONPATH=.
$python -m unittest tests.integration.engines.unittest_suite
}
%endif

%if !%{with test}
%files %{python_files}
%doc README.rst
%license LICENSE
%{python_sitelib}/pook
%{python_sitelib}/pook-%{version}*-info
%endif

%changelog
