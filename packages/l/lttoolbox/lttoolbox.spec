#
# spec file for package lttoolbox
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


Name:           lttoolbox
%define lname   liblttoolbox3
Version:        3.8.3
Release:        0
Summary:        Toolbox for lexical processing and morphological analysis
License:        GPL-2.0-or-later
Group:          Productivity/Scientific/Other
URL:            https://apertium.org/
Source:         https://github.com/apertium/lttoolbox/archive/v%version.tar.gz
Source1:        lttoolbox-tests-run.sh
BuildRequires:  cmake-full
BuildRequires:  boost-devel
BuildRequires:  gcc-c++
BuildRequires:  libtool
BuildRequires:  utfcpp-devel
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-io)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(libxml-2.0)

%description
lttoolbox is a toolbox for lexical processing, morphological analysis
and generation of words. Analysis is the process of splitting a word
(e.g. cats) into its lemma 'cat' and the grammatical information
<neutrum,plural>. Generation is the opposite process.

The package provides three programs, lt-comp, the compiler,
lt-proc, the processor, and lt-expand, which generates all possible
mappings between surface forms and lexical forms in the dictionary.

%package -n %lname
Summary:        Library for lexical processing and morphological analysis
Group:          System/Libraries

%description -n %lname
lttoolbox is a toolbox for lexical processing, morphological analysis
and generation of words. Analysis is the process of splitting a word
(e.g. cats) into its lemma 'cat' and the grammatical information
<neutrum,plural>. Generation is the opposite process.

%package devel
Summary:        Development files for the Lexical Toolbox
Group:          Development/Libraries/C and C++
Requires:       %lname = %version

%description devel
lttoolbox is a toolbox for lexical processing, morphological analysis
and generation of words. Analysis is the process of splitting a word
(e.g. cats) into its lemma 'cat' and the grammatical information
<neutrum,plural>. Generation is the opposite process.

This subpackage contains the development files for lttoolbox.

%package tests
Summary:        Upstream testsuite for lttoolbox
Requires:       lttoolbox = %version-%release
Requires:       python3
Requires:       coreutils
Requires:       sed
BuildArch:      noarch

%description tests
The upstream functional tests for lttoolbox. They run the installed
lt- programs against the test data from the source tarball.

Run %_libexecdir/lttoolbox-tests/run to execute the testsuite.

%prep
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

mkdir -pv "%buildroot/%_libexecdir/%name-tests"
cp -a tests "%buildroot/%_libexecdir/%name-tests/tests"
rm -fv "%buildroot/%_libexecdir/%name-tests/tests/README" \
	"%buildroot/%_libexecdir/%name-tests/tests/lt_proc/null_flush_invalid_stream_format.py"
testfile="%buildroot/%_libexecdir/%name-tests/tests/run_tests.py"
grep -q '^#!' "$testfile" || { echo 'run_tests.py has no shebang' >&2; exit 1; }
sed -i '1s|^#!.*|#!%_bindir/python3|' "$testfile"
install -Dpm 0755 %SOURCE1 "%buildroot/%_libexecdir/%name-tests/run"
runfile="%buildroot/%_libexecdir/%name-tests/run"
grep -q '@BINDIR@' "$runfile" || { echo '@BINDIR@ missing in tests runner' >&2; exit 1; }
sed -i 's|@BINDIR@|%_bindir|' "$runfile"

%check
%ctest

%ldconfig_scriptlets -n %lname

%files
%_bindir/lt-*
%_bindir/lsx-*
%_datadir/lttoolbox
%_mandir/man1/lsx-*.1*
%_mandir/man1/lt-*.1*
%doc README.md
%license COPYING

%files -n %lname
%_libdir/liblttoolbox.so.*

%files devel
%_includedir/%name/
%_libdir/liblttoolbox.so
%_libdir/pkgconfig/*.pc

%files tests
%license COPYING
%_libexecdir/%name-tests/

%changelog
