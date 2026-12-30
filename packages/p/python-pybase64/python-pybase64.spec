#
# spec file for package python-pybase64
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


%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
%{?sle15_python_module_pythons}
Name:           python-pybase64
Version:        1.6.0
Release:        0
Summary:        Fast Base64 encoding/decoding
License:        BSD-2-Clause AND (Apache-2.0 OR MIT)
URL:            https://github.com/mayeut/pybase64
Source:         https://files.pythonhosted.org/packages/source/p/pybase64/pybase64-%{version}.tar.gz
# PATCH-FIX-OPENSUSE pybase64-no-cmake-fallback.patch: drop the
# cmake-fallback override stanza using "if.not.env" (needs
# scikit-build-core >= 1.1.2; Factory ships 1.0.3).
Patch0:         pybase64-no-cmake-fallback.patch
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest}
# Upstream pyproject.toml build-system requires scikit-build-core>=1
# (setuptools backend dropped at 1.5.3); ninja is its default generator.
BuildRequires:  %{python_module scikit-build-core >= 1}
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  python-rpm-macros
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
%python_subpackages

%description
pybase64 provides a fast Base64 implementation for Python using the SIMD
(Single Instruction, Multiple Data) accelerated simdutf library, with a
scalar libbase64 fallback. It exposes drop-in replacements for the
standard library base64 encode and decode functions and ships a command
line tool.

%prep
%autosetup -p1 -n pybase64-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
# Drop extension sources the wheel ships (*.cpp since 1.6.0).
%python_expand find %{buildroot}%{$python_sitearch} -name '*.cpp' -delete
%python_clone -a %{buildroot}%{_bindir}/pybase64
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
# Only self-contained tests run (test_sbom asserts a PyPI-wheel SBOM);
# the round trip below covers the C extension.
%pytest_arch tests/test_main.py tests/test_arg_types.py tests/test_packaging.py -m "not pypi_distribution"
# Also exercise the
# built C extension with a round trip.
%python_expand PYTHONPATH=%{buildroot}%{$python_sitearch} $python -c "import pybase64; assert pybase64.b64decode(pybase64.b64encode(b'hello world')) == b'hello world'"

%post
%python_install_alternative pybase64

%postun
%python_uninstall_alternative pybase64

%pre
%python_libalternatives_reset_alternative pybase64

%files %{python_files}
%license LICENSE
%doc README.rst
%python_alternative %{_bindir}/pybase64
%{python_sitearch}/pybase64
%{python_sitearch}/pybase64-%{version}.dist-info

%changelog
