#
# spec file for package python-django-ninja-cursor-pagination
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


# The PyPI sdist does not ship the tests, and upstream has no tags: this is the
# commit 0.1.0 was released from (PyPI upload 2024-08-01 20:42 UTC)
%global commit  2cc22187885b9a12956530a00e554c7a6012de63
Name:           python-django-ninja-cursor-pagination
Version:        0.1.0
Release:        0
Summary:        A Django Ninja extension for cursor-based pagination
License:        Apache-2.0
URL:            https://github.com/kitware-resonant/django-ninja-cursor-pagination
Source:         https://github.com/kitware-resonant/django-ninja-cursor-pagination/archive/%{commit}.tar.gz#/django-ninja-cursor-pagination-%{version}.tar.gz
BuildRequires:  %{python_module hatch_vcs}
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module Django >= 3.2}
BuildRequires:  %{python_module django-ninja}
BuildRequires:  %{python_module pytest-django}
BuildRequires:  %{python_module pytest}
# /SECTION
Requires:       python-Django >= 3.2
Requires:       python-django-ninja
BuildArch:      noarch
%python_subpackages

%description
This library adds a new pagination class for use with django-ninja
which supports cursor-based pagination.

%prep
%autosetup -p1 -n django-ninja-cursor-pagination-%{commit}

%build
# the version comes from git, which the archive does not carry
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%pytest

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitelib}/ninja_cursor_pagination
%{python_sitelib}/django_ninja_cursor_pagination-%{version}.dist-info

%changelog
