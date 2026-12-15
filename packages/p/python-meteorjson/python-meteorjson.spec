#
# spec file for package python-meteorjson
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

# Legal-Review-Notice: same tag as orjson 3.13.0.
# - only new linked dep is encoding_rs (BSD-3-Clause, permissive).
# - Unicode-3.0/LLVM-exception build-time-only; no new copyleft.
%{?sle15_python_module_pythons}
Name:           python-meteorjson
Version:        3.13.0
Release:        0
Summary:        Fast, correct Python JSON library supporting dataclasses, datetimes, and numpy
License:        (Apache-2.0 OR MIT) AND MPL-2.0
URL:            https://github.com/trailofbits/meteorjson
Source0:        https://files.pythonhosted.org/packages/source/m/meteorjson/meteorjson-%{version}.tar.gz
# PATCH-FIX-UPSTREAM test-issue19-small-stack-thread.patch gh#trailofbits/meteorjson#116 boo#1295761 -- thread-based small-stack test; ulimit -s 96 no longer fits the interpreter
Patch0:         test-issue19-small-stack-thread.patch
BuildRequires:  %{python_module base >= 3.10}
# Upstream declares build-system requires maturin>=1,<2: keep that floor
# so the package stays resolvable on Leap 16 (maturin 1.8.7 there).
BuildRequires:  %{python_module maturin >= 1}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# Cargo.toml rust-version is 1.95
BuildRequires:  rust >= 1.95
# SECTION test requirements
BuildRequires:  %{python_module Faker}
BuildRequires:  %{python_module numpy}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module python-dateutil}
BuildRequires:  %{python_module pytz}
BuildRequires:  timezone
%ifarch x86_64
BuildRequires:  %{python_module pendulum}
BuildRequires:  %{python_module psutil}
%endif
# /SECTION
%python_subpackages

%description
meteorjson is a fast and correct JSON library for Python.
It is a drop-in fork of orjson, keeping an orjson 3.13.0 API
stability guarantee.

%prep
%autosetup -p1 -n meteorjson-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
donttest="bydefaultnothingfails"
%ifarch %{ix86} %{arm32}
# test_numpy_array_d1_uintp and test_numpy_array_d1_intp fail on 32bit
donttest="$donttest or test_numpy_array_d1_intp or test_numpy_array_d1_uintp"
%endif
%ifarch ppc64le
# test_memory_loads_keys occasionally fails (crashes) on ppc64le
donttest="$donttest or test_memory_loads_keys"
%endif

%pytest_arch -k "not ($donttest)"

%files %{python_files}
%doc README.md CHANGELOG.md
%license LICENSE-APACHE LICENSE-MIT LICENSE-MPL-2.0
%{python_sitearch}/meteorjson
%{python_sitearch}/meteorjson-%{version}.dist-info

%changelog
