#
# spec file for package python-numcodecs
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


%{?sle15_python_module_pythons}
%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "test"
%define psuffix -test
%bcond_without test
%else
%define psuffix %{nil}
%bcond_with test
%endif
Name:           python-numcodecs%{psuffix}
Version:        0.17.1
Release:        0
Summary:        Buffer compression and transformation codecs
License:        MIT
URL:            https://github.com/zarr-developers/numcodecs
Source:         https://files.pythonhosted.org/packages/source/n/numcodecs/numcodecs-%{version}.tar.gz
# PATCH-FIX-OPENSUSE Do not attempt to ship 3rd party licenses
Patch0:         numcodecs-use-systemlibs.patch
# PATCH-FIX-OPENSUSE numcodecs-blosc-snappy-test.patch code@bnavigator.de -- allow testing snappy from the systemlib c-blosc compressors
Patch1:         numcodecs-blosc-snappy-test.patch
BuildRequires:  %{python_module Cython >= 3.1}
BuildRequires:  %{python_module base >= 3.12}
BuildRequires:  %{python_module build}
BuildRequires:  %{python_module meson-python >= 0.17}
BuildRequires:  %{python_module numpy-devel >= 2}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools_scm > 6.2}
BuildRequires:  %{python_module wheel}
BuildRequires:  blosc-devel >= 1.21.5
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  meson >= 1.6.0
BuildRequires:  ninja
BuildRequires:  patchelf >= 0.11.0
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  pkgconfig(liblz4) >= 1.9.3
BuildRequires:  pkgconfig(libzstd) >= 1.5.5
BuildRequires:  pkgconfig(zlib) >= 1.2.13
Requires:       python-numpy >= 1.24
Requires:       python-typing_extensions
Suggests:       python-msgpack
Suggests:       python-pcodec
Suggests:       (python-zfpy >= 1 with python-numpy < 2)
%if %{with test}
BuildRequires:  %{python_module msgpack}
BuildRequires:  %{python_module numcodecs = %{version}}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module pyzstd}
BuildRequires:  %{python_module zarr >= 3 if %python-base >= 3.12}
BuildRequires:  zstd
%endif
# /SECTION
%python_subpackages

%description
A Python package providing buffer compression and transformation codecs for use
in data storage and communication applications.

%prep
%autosetup -p1 -n numcodecs-%{version}
# use system libraries instead of bundled ones
rm -r c-blosc
sed -i 's/--cov=numcodecs --cov-report xml//' pyproject.toml

%build
%if !%{with test}
export CFLAGS="%{optflags}"
# Single line + '.' required: %%pyproject_wheel breaks on '\' continuations
%pyproject_wheel -Csetup-args=-Dsystem_blosc=enabled -Csetup-args=-Dsystem_zstd=enabled -Csetup-args=-Dsystem_lz4=enabled .
%endif

%install
%if !%{with test}
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}
%endif

%if %{with test}
%check
# pcodec not in the distribution
%pytest_arch --pyargs numcodecs -rsfE --ignore=%{$python_sitearch}/numcodecs/pcodec.py
%endif

%if !%{with test}
%files %{python_files}
%doc README.rst
%license LICENSE.txt
%{python_sitearch}/numcodecs
%{python_sitearch}/numcodecs-%{version}.dist-info
%endif

%changelog
