#
# spec file for package python-orjson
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
Name:           python-orjson
Version:        3.13.0
Release:        0
Summary:        Fast, correct Python JSON library supporting dataclasses, datetimes, and numpy
License:        (Apache-2.0 OR MIT) AND MPL-2.0
URL:            https://github.com/ijl/orjson
Source0:        orjson-%{version}.tar.xz
Source1:        vendor.tar.xz
# PATCH-FIX-UPSTREAM CVE-2026-120506-serializer-writer-bounds.patch bsc#1295812 bsc#1295816 mcepl@suse.com
# Guard serializer writer bounds (meteorjson PR #2; fixes CVE-2026-120506, CVE-2026-111186, CERT VU#691395)
Patch0:         CVE-2026-120506-serializer-writer-bounds.patch
# PATCH-FIX-UPSTREAM CVE-2026-111182-dict-key-hash-collision.patch bsc#1294855 mcepl@suse.com
# Fix deserialization of hash-colliding object keys (meteorjson PR #57)
Patch1:         CVE-2026-111182-dict-key-hash-collision.patch
# PATCH-FIX-UPSTREAM CVE-2026-111189-reject-released-memoryview.patch bsc#1295814 mcepl@suse.com
# Reject released memoryviews before parsing (meteorjson PR #67)
Patch2:         CVE-2026-111189-reject-released-memoryview.patch
# PATCH-FIX-UPSTREAM GHSA-qqhf-38q8-r27p-dataclass-namespace-leak.patch mcepl@suse.com
# Fix dataclass namespace reference leak on CPython 3.12+ (meteorjson GHSA-qqhf-38q8-r27p)
Patch3:         GHSA-qqhf-38q8-r27p-dataclass-namespace-leak.patch
# PATCH-FIX-UPSTREAM GHSA-qrww-563p-hxwh-tzinfo-utcoffset-segfault.patch mcepl@suse.com
# Handle timezone callback errors during datetime serialization (meteorjson GHSA-qrww-563p-hxwh)
Patch4:         GHSA-qrww-563p-hxwh-tzinfo-utcoffset-segfault.patch
# PATCH-FIX-UPSTREAM GHSA-42ff-wvjr-wm4m-numpy-datetime-segfault.patch mcepl@suse.com
# Guard NULL dtype/descr lookup for NumPy datetime arrays (meteorjson GHSA-42ff-wvjr-wm4m)
Patch5:         GHSA-42ff-wvjr-wm4m-numpy-datetime-segfault.patch
BuildRequires:  %{python_module base >= 3.9}
BuildRequires:  %{python_module maturin >= 1.9.2}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
# Requires rust 1.95 since v3.11.9
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# TODO: de-vendor yyjson in include/yyjson
# BuildRequires: yyjson-devel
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
orjson is a fast JSON library for Python.
It benchmarks as the fastest Python library for JSON.

%prep
%autosetup -p1 -a1 -n orjson-%{version}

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
%{python_sitearch}/orjson
%{python_sitearch}/orjson-%{version}.dist-info

%changelog
