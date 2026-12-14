#
# spec file for package opencc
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


Name:           opencc
Version:        1.4.2
Release:        0
Summary:        Open Chinese Convert
License:        Apache-2.0
URL:            https://github.com/BYVoid/OpenCC
Source:         https://github.com/BYVoid/OpenCC/archive/ver.%{version}/OpenCC-%{version}.tar.gz
Source1:        opencc-tests-run
Patch1:         opencc-golden-optional-jieba.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
# needed to generate some docu files
BuildRequires:  python3-base
BuildRequires:  pkgconfig(RapidJSON)

%description
OpenCC is an opensource project for conversion between Traditional
Chinese and Simplified Chinese, which supports phrase-level conversion
and regional idioms among Mainland China, Taiwan and Hong kong.

%package -n libopencc1_4
Summary:        Open Chinese Convert
Requires:       %{name}-data

%description -n libopencc1_4
OpenCC is an opensource project for conversion between Traditional
Chinese and Simplified Chinese, which supports phrase-level conversion
and regional idioms among Mainland China, Taiwan and Hong kong.

This package provides shared libraries of OpenCC.

%package data
Summary:        Dictionaries for Open Chinese Convert

%description data
OpenCC is an opensource project for conversion between Traditional
Chinese and Simplified Chinese, which supports phrase-level conversion
and regional idioms among Mainland China, Taiwan and Hong kong.

This package provides dictionaries and patterns used by libraries/
binaries of OpenCC.

%package devel
Summary:        Open Chinese Convert
Requires:       %{name} = %{version}

%description devel
OpenCC is an opensource project for conversion between Traditional
Chinese and Simplified Chinese, which supports phrase-level conversion
and regional idioms among Mainland China, Taiwan and Hong kong.

This package provides development headers for OpenCC.

%package tests
Summary:        Upstream functional tests for OpenCC
BuildArch:      noarch
Requires:       coreutils
Requires:       opencc = %{version}-%{release}
Requires:       opencc-data = %{version}-%{release}
Requires:       python3-base

%description tests
OpenCC is an opensource project for conversion between Traditional
Chinese and Simplified Chinese, which supports phrase-level conversion
and regional idioms among Mainland China, Taiwan and Hong kong.

This package contains the upstream golden conversion tests. Run
%{_libexecdir}/opencc-tests/run to test the installed opencc command
line tool against the installed dictionaries and configurations.

%prep
%setup -q -n OpenCC-ver.%{version}
%autopatch -p1

%build
# Jieba is an optional loadable segmentation plugin, shipped separately per upstream
%cmake \
  -DBUILD_OPENCC_JIEBA_PLUGIN=OFF \
  -DCMAKE_SKIP_RPATH=OFF \
  -DENABLE_GTEST=ON \
  -DINSTALL_GTEST=OFF \
  -DUSE_SYSTEM_RAPIDJSON=ON
%make_jobs

%install
%cmake_install
find %{buildroot} -name "*.a" -delete -print

# Install the upstream golden conversion tests and their runner.
testsdir=%{buildroot}%{_libexecdir}/opencc-tests
install -d "$testsdir/test/golden/input" "$testsdir/test/golden/output"
install -m 0644 test/golden/golden_convert_test.py "$testsdir/test/golden/"
install -m 0644 test/golden/input/us_constitution_zhs.txt "$testsdir/test/golden/input/"
set -- test/golden/output/*.txt
test $# -eq 10 || {
  echo "unexpected number of golden outputs" >&2
  exit 1
}
for cfg in s2hk s2hk_jieba s2hkp s2hkp_jieba s2t s2t_jieba s2tw s2tw_jieba s2twp s2twp_jieba; do
  test -f "test/golden/output/us_constitution_zhs.$cfg.txt" || {
    echo "missing golden output for $cfg" >&2
    exit 1
  }
  install -m 0644 "test/golden/output/us_constitution_zhs.$cfg.txt" "$testsdir/test/golden/output/"
done
install -m 0755 %{SOURCE1} "$testsdir/run"
grep -q '^#!/usr/bin/env python3$' "$testsdir/test/golden/golden_convert_test.py" || {
  echo "unexpected golden test shebang" >&2
  exit 1
}
sed -i '1{/^#!/d}' "$testsdir/test/golden/golden_convert_test.py"
sed -i -e 's|@BINDIR@|%{_bindir}|g' -e 's|@DATADIR@|%{_datadir}|g' -e 's|@PREFIX@|%{_prefix}|g' "$testsdir/run"
if grep -q '@BINDIR@\|@DATADIR@\|@PREFIX@' "$testsdir/run"; then
  echo "unreplaced path placeholder in opencc-tests-run" >&2
  exit 1
fi

%check
%ctest

%post -n libopencc1_4 -p /sbin/ldconfig
%postun -n libopencc1_4 -p /sbin/ldconfig

%files
%{_bindir}/%{name}
%{_bindir}/%{name}_dict
%{_bindir}/%{name}_phrase_extract
%doc AUTHORS NEWS.md README.md
%license LICENSE

%files data
%{_datadir}/%{name}/

%files -n libopencc1_4
%{_libdir}/libopencc.so.1.4
%{_libdir}/libopencc.so.%{version}

%files devel
%{_includedir}/%{name}/
%{_libdir}/libopencc.so
%{_libdir}/cmake/opencc
%{_libdir}/pkgconfig/opencc.pc

%files tests
%license LICENSE
%dir %{_libexecdir}/opencc-tests
%dir %{_libexecdir}/opencc-tests/test
%dir %{_libexecdir}/opencc-tests/test/golden
%dir %{_libexecdir}/opencc-tests/test/golden/input
%dir %{_libexecdir}/opencc-tests/test/golden/output
%{_libexecdir}/opencc-tests/run
%{_libexecdir}/opencc-tests/test/golden/golden_convert_test.py
%{_libexecdir}/opencc-tests/test/golden/input/us_constitution_zhs.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2hk.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2hk_jieba.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2hkp.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2hkp_jieba.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2t.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2t_jieba.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2tw.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2tw_jieba.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2twp.txt
%{_libexecdir}/opencc-tests/test/golden/output/us_constitution_zhs.s2twp_jieba.txt

%changelog
