#
# spec file for package python-kgcss
#
# Copyright (c) 2026 SUSE LLC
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


%define skip_python313 1

Name:           python-kgcss
Version:        1.4.1
Release:        0
Summary:        A fast and comprehensive CSS library for Python, with a C99 backend
License:        BSD-3-Clause
URL:            https://github.com/kovidgoyal/kgcss
Source:         https://files.pythonhosted.org/packages/source/k/kgcss/kgcss-%{version}.tar.gz
ExclusiveArch:  x86_64
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 77}
BuildRequires:  %{python_module wheel}
BuildRequires:  %{python_module devel >= 3.14}
# BEGIN: TESTING
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module hypothesis}
# END: TESTING
BuildRequires:  fdupes

%python_subpackages

%description
Fast and comprehensive CSS handling: tokenizing, parsing, a mutable object model, serialization, selector matching, media queries, colors, fonts and shorthands, with a C99 backend

%prep
%autosetup -p1 -n kgcss-%{version}

%build
export CFLAGS="%{optflags}"
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
%pytest_arch

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitearch}/kgcss
%{python_sitearch}/kgcss-%{version}.dist-info

%changelog
