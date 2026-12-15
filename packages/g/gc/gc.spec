#
# spec file for package gc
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


Name:           gc
Version:        8.2.12
Release:        0
Summary:        A garbage collector for C and C++
License:        BSD-3-Clause
Group:          Development/Libraries/C and C++
URL:            http://www.hboehm.info/gc/

#Git-Clone:	https://github.com/bdwgc/bdwgc
Source:         https://github.com/bdwgc/bdwgc/releases/download/v%version/%name-%version.tar.gz
Source1:        gc-tests-run.sh
BuildRequires:  autoconf >= 2.64
BuildRequires:  c++_compiler
BuildRequires:  libtool
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(atomic_ops)

%description
The Boehm-Demers-Weiser conservative garbage collector can be used as a
garbage collecting replacement for C malloc or C++ new. It allows you
to allocate memory basically as you normally would, without explicitly
deallocating memory that is no longer useful. The collector
automatically recycles memory when it determines that it can no longer
be otherwise accessed.

%package -n libgc1
Summary:        A garbage collector for C and C++
Group:          System/Libraries
%ifarch ppc64
# bug437293
Obsoletes:      boehm-gc-64bit
%endif

%description -n libgc1
The Boehm-Demers-Weiser conservative garbage collector can be used as a
garbage collecting replacement for C malloc or C++ new. It allows you
to allocate memory basically as you normally would, without explicitly
deallocating memory that is no longer useful. The collector
automatically recycles memory when it determines that it can no longer
be otherwise accessed.

%package devel
Summary:        A garbage collector for C and C++
Group:          Development/Libraries/C and C++
Provides:       gc:%_includedir/gc/gc.h
Requires:       glibc-devel
Requires:       libatomic_ops-devel
Requires:       libgc1 = %version

%description devel
The Boehm-Demers-Weiser conservative garbage collector can be used as a
garbage collecting replacement for C malloc or C++ new. It allows you
to allocate memory basically as you normally would, without explicitly
deallocating memory that is no longer useful. The collector
automatically recycles memory when it determines that it can no longer
be otherwise accessed.

%package tests
Summary:        Upstream testsuite for gc
Requires:       libgc1 = %version-%release
Requires:       coreutils

%description tests
The upstream test programs for the Boehm-Demers-Weiser conservative
garbage collector. Run %_libexecdir/gc-tests/run to test the installed
libraries.

%prep
%autosetup -p0

%build
autoreconf -fi

# see https://bugzilla.redhat.com/689877
export CPPFLAGS="-DUSE_GET_STACKBASE_FOR_MAIN"
%configure --disable-static --docdir="%_docdir/%name" --with-gnu-ld \
	--enable-cplusplus --enable-large-config --enable-threads=posix \
	--enable-parallel-mark --with-libatomic-ops=yes
# --with-libatomic-ops=yes means to use the system library

%make_build

# Build the upstream check programs for the -tests subpackage. No test
# runs here; the full upstream suite still runs below.
#
%make_build check TESTS= CFLAGS="%optflags -g0" CXXFLAGS="%optflags -g0"

%install
%make_install
rm -Rf "%buildroot/%_datadir/gc" "%buildroot/%_libdir"/*.la
for i in README.Mac README.OS2 README.win32; do
	rm -f "%buildroot/%_docdir/%name/$i"
done

# The upstream TESTS variable is the authoritative list: a new upstream
# test is shipped automatically, and a registered test that was not
# built fails the build instead of silently dropping out.
#
tests=$(make -s --no-print-directory \
	--eval='print-gc-tests: ; @echo $(TESTS)' print-gc-tests) || exit 1
[ -n "$tests" ] || { echo "gc: upstream TESTS is empty" >&2; exit 1; }
#
# staticrootstest is registered but not shipped: upstream builds its two
# helper libraries as check_LTLIBRARIES with -rpath /nowhere, so they
# carry a build-tree RUNPATH and no install rule. Shipping them would
# change the helper linkage; the test still runs in %%check.
#
skip_tests="staticrootstest"
ship_tests=""
for i in $tests; do
	case " $skip_tests " in *" $i "*) continue ;; esac
	ship_tests="$ship_tests $i"
done
[ -n "$ship_tests" ] || { echo "gc: no tests left to ship" >&2; exit 1; }

install -d "%buildroot/%_libexecdir/gc-tests/bin"
for i in $ship_tests; do
	if [ ! -x ".libs/$i" ]; then
		echo "gc: .libs/$i was not built" >&2
		exit 1
	fi
	install -m 0755 ".libs/$i" "%buildroot/%_libexecdir/gc-tests/bin/$i"
	strip --strip-unneeded "%buildroot/%_libexecdir/gc-tests/bin/$i"
done
for i in $ship_tests; do
	echo "$i"
done > "%buildroot/%_libexecdir/gc-tests/tests.list"
install -D -m 0755 "%SOURCE1" "%buildroot/%_libexecdir/gc-tests/run"
runfile="%buildroot/%_libexecdir/gc-tests/run"
grep -q '@LIBDIR@' "$runfile" || { echo "gc: @LIBDIR@ not in $runfile" >&2; exit 1; }
sed -i 's|@LIBDIR@|%_libdir|g' "$runfile"

%check
%if !0%{?qemu_user_space_build}
%make_build check -j1
%endif

%ldconfig_scriptlets -n libgc1

%files -n libgc1
%_libdir/libcord.so.1*
%_libdir/libgc*.so.1*

%files devel
%_docdir/%name/
%_libdir/libcord.so
%_libdir/libgc*.so
%_libdir/pkgconfig/*.pc
%_mandir/man3/gc.3*
%_includedir/gc*

%files tests
%dir %_libexecdir/gc-tests
%dir %_libexecdir/gc-tests/bin
%_libexecdir/gc-tests/run
%_libexecdir/gc-tests/tests.list
%_libexecdir/gc-tests/bin/*

%changelog
