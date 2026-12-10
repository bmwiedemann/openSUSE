#
# spec file for package python-django-treebeard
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


Name:           python-django-treebeard
Version:        5.0.5
Release:        0
Summary:        Efficient tree implementations for Django
License:        Apache-2.0
Group:          Development/Languages/Python
URL:            https://github.com/django-treebeard/django-treebeard/
Source:         https://files.pythonhosted.org/packages/source/d/django-treebeard/django_treebeard-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-Django >= 5.2
BuildArch:      noarch
# SECTION test requirements
BuildRequires:  %{python_module Django >= 5.2}
BuildRequires:  %{python_module pytest-django >= 4.0}
BuildRequires:  %{python_module pytest}
# /SECTION
%python_subpackages

%description
django-treebeard is a library that implements three efficient tree implementations
for the Django Web Framework:

- Adjacency List
- Materialized Path
- Nested Sets

%prep
%autosetup -p1 -n django_treebeard-%{version}

sed -i 's/\r//' README.md UPDATING

%build
%pyproject_wheel

%install
%pyproject_install
%fdupes %{buildroot}%{python_sitelib}

%check
cat << EOF >>pytest.ini
[pytest]
DJANGO_SETTINGS_MODULE = tests.settings
python_files = tests.py test_*.py *_tests.py
django_find_project = false
markers =
    django_db
EOF
export DJANGO_SETTINGS_MODULE=tests.settings
PYTHONPATH=.
# test_large_string fails on slow virtualized/emulated builders due to strict 0.5s limit
%pytest -k 'not test_large_string'

%files %{python_files}
%license LICENSE
%doc README.md UPDATING
%{python_sitelib}/treebeard
%{python_sitelib}/django_treebeard-%{version}*-info

%changelog
