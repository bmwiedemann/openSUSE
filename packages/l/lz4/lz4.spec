#
# spec file for package lz4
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


%define lname	liblz4-1
Name:           lz4
Version:        1.11.1
Release:        0
Summary:        Hash-based Predictive Lempel–Ziv compressor
License:        BSD-2-Clause AND GPL-2.0-or-later
Group:          Productivity/Archiving/Compression
URL:            https://lz4.github.io/lz4/
#Git-Clone:	https://github.com/lz4/lz4
Source:         https://github.com/lz4/lz4/archive/v%version.tar.gz
Source10:       lz4-tests-run
Source99:       baselibs.conf
Patch2:         lz-export.diff
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  pkg-config
%{?suse_build_hwcaps_libs}

%description
LZ4 is a lossless data compression algorithm that is focused on
compression and decompression speed. It belongs to the LZ77
(Lempel–Ziv) family of byte-oriented compression schemes. It is a
LZP2 fork and provides better compression ratio for text files.

This subpackage provides a GPL command-line utility to make use of
the LZ4 algorithm.

%package tests
Summary:        Upstream testsuite for lz4
License:        GPL-2.0-or-later
Requires:       %name = %version-%release
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       sed

%description tests
Upstream command line tests for lz4, run against the installed tools.
Run %_libexecdir/lz4-tests/run to execute them; it prints a
pass/fail/skip summary.

%package -n %lname
Summary:        Hash-based predictive Lempel–Ziv compressor
License:        BSD-2-Clause
Group:          System/Libraries

%description -n %lname
LZ4 is a lossless data compression algorithm that is focused on
compression and decompression speed. It belongs to the LZ77
(Lempel–Ziv) family of byte-oriented compression schemes. It is a
LZP2 fork and provides better compression ratio for text files.

This subpackage contains the (de)compressor code as a shared library.

%package -n liblz4-devel
Summary:        Development files for the LZ4 compressor
License:        BSD-2-Clause
Group:          Development/Libraries/C and C++
Requires:       %lname = %version

%description -n liblz4-devel
LZ4 is a lossless data compression algorithm that is focused on
compression and decompression speed. It belongs to the LZ77
(Lempel–Ziv) family of byte-oriented compression schemes. It is a
LZP2 fork and provides better compression ratio for text files.

This subpackage contains libraries and header files for developing
applications that want to make use of liblz4.

%prep
%autosetup -p1

%build
cd build/cmake/
%cmake -DBUILD_STATIC_LIBS:BOOL=OFF
%cmake_build
# Build the CLI test helpers without running the test suite here.
cd %_builddir/%name-%version
%make_build -C tests CFLAGS="-g0" datagen checkFrame

%install
cd build/cmake/
%cmake_install
LD_LIBRARY_PATH="%buildroot/%_libdir" ldd -r "%buildroot/%_bindir/lz4"
%fdupes %buildroot/%_mandir

cd %_builddir/%name-%version
testsdir="%buildroot/%_libexecdir/lz4-tests"
install -d "$testsdir/cli" "$testsdir/data/goldenSamples" "$testsdir/tools"
# tests/Makefile's test-lz4 target names every CLI script it runs.  Derive
# that list here so an upstream rename or drop fails this build instead of
# silently lowering coverage.
expected=$(sed -n 's|^[[:space:]]*\./cli/\(test-lz4[^[:space:]]*\)\.sh.*|\1|p' tests/Makefile | sort -u)
[ -n "$expected" ] || { echo "cannot derive the CLI test list from tests/Makefile" >&2; exit 1; }
for t in $expected; do
	[ -f "tests/cli/$t.sh" ] || { echo "missing tests/cli/$t.sh" >&2; exit 1; }
	install -m 0755 "tests/cli/$t.sh" "$testsdir/cli/"
done
shipped=$(cd tests/cli && ls test-lz4*.sh | sed 's/\.sh$//' | sort)
if [ "$expected" != "$shipped" ]; then
	echo "tests/Makefile and tests/cli disagree on the CLI test set" >&2
	echo "Makefile: $expected" >&2
	echo "cli:      $shipped" >&2
	exit 1
fi
printf '%s\n' "$expected" > "$testsdir/expected-tests"
install -m 0644 tests/data/goldenSamples/*.bin "$testsdir/data/goldenSamples/"
for tool in datagen checkFrame; do
	[ -x "tests/$tool" ] || { echo "missing tests/$tool" >&2; exit 1; }
	install -m 0755 "$(readlink -f "tests/$tool")" "$testsdir/tools/$tool"
	strip --strip-unneeded "$testsdir/tools/$tool"
done
install -d "%buildroot/%_licensedir/lz4-tests"
install -m 0644 tests/data/COPYING "%buildroot/%_licensedir/lz4-tests/COPYING"
install -m 0755 %SOURCE10 "$testsdir/run"

%check
cd build/cmake/
# TS fails on its own help output
%make_build check -k || :

%ldconfig_scriptlets -n %lname

%files
%_bindir/lz4*
%_bindir/unlz4
%_mandir/man1/*.1*

%files -n %lname
%_libdir/liblz4.so.1*

%files -n liblz4-devel
%_includedir/lz4*.h
%_libdir/liblz4.so
%_libdir/pkgconfig/*.pc
%_libdir/cmake/lz4

%files tests
%license %_licensedir/lz4-tests/COPYING
%dir %_licensedir/lz4-tests
%dir %_libexecdir/lz4-tests
%dir %_libexecdir/lz4-tests/cli
%dir %_libexecdir/lz4-tests/data
%dir %_libexecdir/lz4-tests/data/goldenSamples
%dir %_libexecdir/lz4-tests/tools
%_libexecdir/lz4-tests/run
%_libexecdir/lz4-tests/expected-tests
%_libexecdir/lz4-tests/cli/test-lz4*.sh
%_libexecdir/lz4-tests/data/goldenSamples/*.bin
%_libexecdir/lz4-tests/tools/datagen
%_libexecdir/lz4-tests/tools/checkFrame

%changelog
