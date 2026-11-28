#
# spec file for package python-highspy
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

Name:           python-highspy
Version:        1.16.0
Release:        0
Summary:        Linear optimization software
License:        MIT and BSD-3-Clause and Apache-2.0
URL:            https://highs.dev/
Source:         https://github.com/ERGO-Code/HiGHS/archive/refs/tags/v%{version}.tar.gz#/HiGHS-%{version}.tar.gz
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module base >= 3.8}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pybind11-devel}
BuildRequires:  %{python_module numpy}
BuildRequires:  %{python_module scikit-build-core}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest}
BuildRequires:  libhighs-devel = %{version}
BuildRequires:  fdupes
BuildRequires:  cmake
BuildRequires:  binutils
BuildRequires:  gcc-c++
%python_subpackages

%description
Python bindings for HiGHS Linear optimization software.

%prep
%autosetup -p1 -n HiGHS-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%{python_expand %fdupes %{buildroot}%{$python_sitearch}}

%check
%pytest_arch

%files %{python_files}
%doc README.md
%license LICENSE.txt THIRD_PARTY_NOTICES.md
%{python_sitearch}/highspy
%{python_sitearch}/highspy-%{version}.dist-info

%changelog
