#
# spec file for package python-model-bakery-async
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


Name:           python-model-bakery-async
Version:        1.25.0.1
Release:        0
Summary:        Async-enabled fork of model-bakery: smart object creation facility for Django
License:        Apache-2.0
URL:            https://gitlab.com/glitchtip/model_bakery_async
# The PyPI sdist has no tests
Source:         https://gitlab.com/glitchtip/model_bakery_async/-/archive/%{version}/model_bakery_async-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.11}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module uv-build >= 0.9.26}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-Django >= 5.2
# Both ship the model_bakery module
Conflicts:      python-model-bakery
BuildArch:      noarch
# SECTION test requirements
BuildRequires:  %{python_module Django >= 5.2}
BuildRequires:  %{python_module Pillow}
BuildRequires:  %{python_module pytest-asyncio}
BuildRequires:  %{python_module pytest-django}
BuildRequires:  %{python_module pytest}
# /SECTION
%python_subpackages

%description
Model Bakery offers you a smart way to create fixtures for testing in
Django. With a simple and powerful API, you can create many objects with a
single line of code.

model-bakery-async is a fork of model-bakery that adds async-native fixture
creation, baker.amake() / baker.aprepare() and their Baker counterparts, for
use from async def tests on Django's async ORM. It imports as model_bakery,
so install either this package or upstream model-bakery, not both.

%prep
%autosetup -n model_bakery_async-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# As upstream's CI (test-sqlite); the tests import the "tests" package from
# the source tree, so the source tree's model_bakery is moved aside to test
# the installed one
mv model_bakery model_bakery.src
export TEST_DB=sqlite
export PYTHONPATH=$PWD
%pytest

%files %{python_files}
%doc CHANGELOG.md README.md
%license LICENSE
%{python_sitelib}/model_bakery
%{python_sitelib}/model_bakery_async-%{version}.dist-info

%changelog
