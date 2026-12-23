#
# spec file for package appx-util
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2021 Neal Gompa <ngompa13@gmail.com>.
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


Name:           appx-util
Version:        0.5
Release:        0
Summary:        Utility to create Microsoft .appx packages

# See LICENSING.md for details
License:        BSD-3-Clause AND MPL-2.0
URL:            https://github.com/OSInside/appx-util
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        %{name}-tests.run

BuildRequires:  cmake >= 3.11
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  openssl-devel
BuildRequires:  zlib-devel
# For tests
BuildRequires:  python3

# Replacement fork of fb-util-for-appx
Obsoletes:      fb-util-for-appx < %{version}-%{release}
Provides:       fb-util-for-appx = %{version}-%{release}

%description
appx is a tool which creates and optionally signs
Microsoft Windows APPX packages.

%package tests
Summary:        Upstream testsuite for appx-util
License:        BSD-3-Clause AND MPL-2.0
BuildArch:      noarch
Requires:       appx-util = %{version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       python3
Requires:       sed

%description tests
Functional tests from the appx-util source tree. They drive the
installed appx tool. Run %{_libexecdir}/appx-util-tests/run.

%prep
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

mkdir -p %{buildroot}%{_libexecdir}/appx-util-tests
cp -a Tests %{buildroot}%{_libexecdir}/appx-util-tests/
chmod 0644 %{buildroot}%{_libexecdir}/appx-util-tests/Tests/App_TemporaryKey.pfx
for f in %{buildroot}%{_libexecdir}/appx-util-tests/Tests/Test*.py; do
    sed -i '1s|^#!/usr/bin/env python3$|#!/usr/bin/python3|' "$f"
    grep -q '^#!/usr/bin/python3$' "$f" || {
        echo "shebang not rewritten in $f" >&2; exit 1; }
    chmod 0755 "$f"
done
tests_list=%{buildroot}%{_libexecdir}/appx-util-tests/tests.list
grep -oE '^appx_add_test\([A-Za-z0-9_]+\)' CMakeLists.txt |
    sed -E 's|^appx_add_test\((.*)\)$|\1|' | sort > "$tests_list"
[ -s "$tests_list" ] || {
    echo "no appx_add_test entries in CMakeLists.txt" >&2; exit 1; }
for m in $(cat "$tests_list"); do
    [ -f "%{buildroot}%{_libexecdir}/appx-util-tests/Tests/$m.py" ] || {
        echo "$m is registered in CMakeLists.txt but not installed" >&2
        exit 1; }
done
for f in %{buildroot}%{_libexecdir}/appx-util-tests/Tests/Test*.py; do
    b=$(basename "$f" .py)
    grep -qx "$b" "$tests_list" || {
        echo "$b is installed but not registered in CMakeLists.txt" >&2
        exit 1; }
done
install -Dpm0755 %{SOURCE1} %{buildroot}%{_libexecdir}/appx-util-tests/run
grep -q '^APPX_EXE_PATH=@APPX@$' %{buildroot}%{_libexecdir}/appx-util-tests/run || {
    echo 'APPX_EXE_PATH placeholder not found in runner' >&2; exit 1; }
sed -i 's|^APPX_EXE_PATH=@APPX@$|APPX_EXE_PATH=%{_bindir}/appx|' %{buildroot}%{_libexecdir}/appx-util-tests/run

%check
%ctest

%files
%license LICENSE* LICENSING.md
%doc README.md CONTRIBUTING.md
%{_bindir}/appx

%files tests
%license LICENSE* LICENSING.md
%{_libexecdir}/appx-util-tests/

%changelog
