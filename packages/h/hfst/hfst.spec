#
# spec file for package hfst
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


Name:           hfst
Version:        3.17.3
Release:        0
Summary:        Helsinki Finite-State Transducer Technology
License:        Apache-2.0 AND GPL-2.0-only AND GPL-2.0-or-later AND GPL-3.0-only AND GPL-3.0-or-later AND GPL-3.0-only
Group:          Development/Tools/Other
URL:            https://hfst.github.io/
Source:         https://github.com/hfst/hfst/archive/refs/tags/v%version.tar.gz
Source1:        hfst-tests.run
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  flex
BuildRequires:  foma-devel >= 0.9.18+git20210604
BuildRequires:  gcc-c++
BuildRequires:  libtool
BuildRequires:  openfst-devel
BuildRequires:  pkg-config
BuildRequires:  python3-base
BuildRequires:  readline-devel
BuildRequires:  pkgconfig(icu-uc) >= 50
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(ncurses)
BuildRequires:  pkgconfig(zlib)
Requires:       grep
Requires:       sed

%description
The Helsinki Finite-State Transducer software is intended for the
implementation of morphological analyzers and other tools which are
based on weighted and unweighted finite-state transducer technology.

%package -n libhfst57
Summary:        Helsinki Finite-State Transducer C++ API Library
License:        GPL-3.0-only
Group:          System/Libraries

%description -n libhfst57
The Helsinki Finite-State Transducer software is intended for the
implementation of morphological analyzers and other tools which are
based on weighted and unweighted finite-state transducer technology.

%ifarch %ix86
On 32-bit x86, this package requires the presence of SSE2.
%endif

%package -n libhfst_c57
Summary:        Helsinki Finite-State Transducer C API Library
License:        GPL-3.0-only
Group:          System/Libraries

%description -n libhfst_c57
The Helsinki Finite-State Transducer software is intended for the
implementation of morphological analyzers and other tools which are
based on weighted and unweighted finite-state transducer technology.

%package devel
Summary:        Development files for the Helsinki Finite-State Transducer
License:        GPL-3.0-only
Group:          Development/Libraries/C and C++
Requires:       libhfst57 = %version
Requires:       libhfst_c57 = %version

%description devel
The Helsinki Finite-State Transducer software is intended for the
implementation of morphological analyzers and other tools which are
based on weighted and unweighted finite-state transducer technology.

This subpackage contains the files necessary to build programs that
want to make use of the HFST library.

%package tests
Summary:        Upstream functional testsuite for the hfst tools
License:        GPL-3.0-or-later
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       hfst = %version-%release
Requires:       perl
Requires:       sed
BuildArch:      noarch

%description tests
The upstream functional testsuite for the Helsinki Finite-State
Transducer command line tools. Run it against the installed package
with %_libexecdir/hfst-tests/run.

%prep
%autosetup -p1

%build
autoreconf -fiv
%configure --disable-static --with-readline \
	--enable-all-tools --includedir="%_includedir/%name" \
	--with-foma-upstream
%make_build

%install
%make_install
rm -fv "%buildroot/%_libdir"/*.la
# headers not installed
rm -fv "%buildroot/%_libdir/"{libfoma,libfst,libsfst}.so
%fdupes %buildroot/%_prefix

# Install the upstream command line functional testsuite.
testsdir="%buildroot%_libexecdir/hfst-tests"
mkdir -p "$testsdir"
cp -a test/tools/. "$testsdir/"
rm -rf "$testsdir/fsmbook-tests"
rm -f "$testsdir/Makefile" "$testsdir/Makefile.in" "$testsdir/Makefile.am"
rm -rf "$testsdir/.deps" "$testsdir/.libs"
rm -f "$testsdir/empty-file" "$testsdir/empty.txt"
# Record the tests and derived data the build uses, so an upstream
# rename cannot silently drop coverage.
make -C test/tools -s --no-print-directory \
	--eval='print-tests: ; @echo $(TESTS)' print-tests | tr ' ' '\n' > "$testsdir/tests.list"
make -C test/tools -s --no-print-directory \
	--eval='print-data: ; @echo $(check_DATA)' print-data | tr ' ' '\n' > "$testsdir/data.list"
# Point every test at the installed tools.
sed -i -e 's|^[[:space:]]*TOOLDIR=\.\./\.\./tools/src/*$|TOOLDIR=%_bindir|' \
	-e 's|^[[:space:]]*tooldir=\.\./\.\./tools/src/*$|tooldir=%_bindir|' "$testsdir"/*.sh
sed -i -e 's|/hfst-twolc/src/hfst-twolc|/hfst-twolc|' \
	-e 's|hfst-tagger/src/hfst-tag|hfst-tag|' \
	-e 's|hfst-proc/hfst-apertium-proc|hfst-apertium-proc|' \
	-e 's|parsers/hfst-xfst|hfst-xfst|' "$testsdir"/*.sh
# In the build tree the libtool wrappers hand a bare argv[0] to the
# tools; installed tools see the full path, which their --help prints.
sed -i 's|\^Usage: hfst-|Usage: .*hfst-|g' "$testsdir/hfst-check-help.sh"
grep -qF 'Usage: .*hfst-' "$testsdir/hfst-check-help.sh"
grep -q '^TOOLDIR=%_bindir$' "$testsdir/hfst-check-version.sh"
grep -q '^tooldir=%_bindir$' "$testsdir/pmatch-tester.sh"
if grep -rq '\.\./\.\./tools/src' "$testsdir"; then
	echo 'build tree path left in the installed tests' >&2
	exit 1
fi
install -m 0755 "%SOURCE1" "$testsdir/run"
sed -i 's|@BINDIR@|%_bindir|' "$testsdir/run"
%fdupes "$testsdir"

%ifarch %ix86 x86_64
%check
# https://github.com/hfst/hfst/issues/584 / other distros also do not run check
%make_build check -j1
%endif

%ldconfig_scriptlets -n libhfst57
%ldconfig_scriptlets -n libhfst_c57

%files
%_bindir/hfst*
%_mandir/man1/*.1*
%doc NEWS README
%license COPYING

%files tests
%license COPYING
%_libexecdir/hfst-tests/

%files -n libhfst57
%_libdir/libhfst.so.*

%files -n libhfst_c57
%_libdir/libhfst_c.so.*

%files devel
%_includedir/*
%_libdir/libhfst.so
%_libdir/libhfst_c.so
%_libdir/pkgconfig/*.pc
%_datadir/aclocal/

%changelog
