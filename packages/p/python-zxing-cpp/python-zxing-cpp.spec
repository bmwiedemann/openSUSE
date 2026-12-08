#
# spec file for package python-zxing-cpp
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


Name:           python-zxing-cpp
Version:        3.2.1
Release:        0
Summary:        Python bindings for the zxing-cpp barcode library
License:        Apache-2.0
URL:            https://github.com/zxing-cpp/zxing-cpp
Source:         https://github.com/zxing-cpp/zxing-cpp/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  python-rpm-macros
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  cmake >= 3.15
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module nanobind-devel}
BuildRequires:  %{python_module numpy}
BuildRequires:  %{python_module Pillow}
BuildRequires:  %{python_module pybind11}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module pybind11-devel}
BuildRequires:  %{python_module scikit-build-core >= 0.12}
BuildRequires:  %{python_module setuptools >= 42}
BuildRequires:  %{python_module setuptools_scm}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  cmake(zint) >= 2.16.0
%python_subpackages

%description
Python bindings for the zxing-cpp barcode library

%prep
%autosetup -p1 -n zxing-cpp-%{version}

%build
export CFLAGS="%{optflags}"
export CXXFLAGS="%{optflags}"
export SKBUILD_CMAKE_DEFINE="ZXING_USE_BUNDLED_ZINT=OFF;ZXING_DEPENDENCIES=LOCAL"
pushd wrappers/python
%pyproject_wheel
popd

%install
pushd wrappers/python
%pyproject_install
popd
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
pushd wrappers/python
%pytest_arch test.py
popd

%files %{python_files}
%{python_sitearch}/zxing_cpp-%{version}.dist-info
%{python_sitearch}/zxingcpp/

%changelog
