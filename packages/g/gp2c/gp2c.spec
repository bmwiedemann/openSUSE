#
# spec file for package gp2c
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


Name:           gp2c
Version:        0.0.15
Release:        0
Summary:        GP script to PARI C program compiler
License:        GPL-2.0-only
Group:          Productivity/Scientific/Math
URL:            https://pari.math.u-bordeaux.fr/
#Git-Clone:	https://pari.math.u-bordeaux.fr/git/gp2c.git
#Git-Web:	https://pari.math.u-bordeaux.fr/cgi-bin/gitweb.cgi
Source:         https://pari.math.u-bordeaux.fr/pub/pari/GP2C/gp2c-%version.tar.gz
Source2:        https://pari.math.u-bordeaux.fr/pub/pari/GP2C/gp2c-%version.tar.gz.asc
Source8:        func219.dsc
Source9:        %name.keyring
Source10:       gp2c-tests-run
Source11:       gp2c-tests-module-build
Source12:       gp2c.rpmlintrc
BuildRequires:  fdupes
BuildRequires:  pari-devel
BuildRequires:  pari-gp

%description
The gp2c compiler is a package for translating GP routines into the C
programming language, so that they can be compiled and used with the PARI
system or the GP calculator.

The main advantage of doing this is to speed up computations and to include
your own routines within the preexisting GP ones. It may also find bugs in GP
scripts.

%package tests
Summary:        Upstream testsuite for %name
License:        GPL-2.0-only
Requires:       %name = %version-%release
Requires:       coreutils
Requires:       diffutils
Requires:       gcc
Requires:       grep
Requires:       pari-gp
Requires:       sed

%description tests
The upstream testsuite for gp2c. It translates GP scripts to C, compiles
the generated code against the installed PARI library, and compares the
output with the reference results.

Run %_libexecdir/gp2c-tests/run to execute the testsuite.

%prep
%autosetup -p1
cp -av %_sourcedir/func219.dsc desc/

%build
%configure --docdir="%_docdir/%name" CFLAGS="%optflags -fno-common"
%make_build

%install
%make_install
%fdupes %buildroot/%_prefix

%if !0%{?debug_build} && !0%{?asan_build}
tdir="%buildroot/%_libexecdir/gp2c-tests"
install -d "$tdir"/bin "$tdir"/include "$tdir"/lib "$tdir"/scripts
for suite in test test2 test3 test4 test5; do
	install -d "$tdir/$suite"
	cp -a "$suite"/gp "$suite"/input "$suite"/res "$tdir/$suite/"
done
# PARI headers are test fixtures for compiling the generated C.
[ -d %_includedir/pari ] || { echo "PARI headers missing" >&2; exit 1; }
cp -a %_includedir/pari "$tdir/include/"
[ -r %_libdir/pari.cfg ] || { echo "pari.cfg missing" >&2; exit 1; }
pariver=$( . %_libdir/pari.cfg; echo "$pari_release" )
pari_soname=$( . %_libdir/pari.cfg; echo "lib$libpari_base.so$soname" )
sed -e "s|@PARI_VERSION@|$pariver|g" scripts/runtest.in > "$tdir/scripts/runtest"
sed -e 's|@PARI_RUNTEST@||g' \
	-e 's|@GP_PATH@|%_bindir/gp|g' \
	-e 's|@PARI_MODULE_BUILD@|%_libexecdir/gp2c-tests/bin/gp2c-tests-module-build %%s|g' \
	-e 's|@ECHON@|-n|g' \
	-e 's|@ECHOC@||g' \
	-e 's|@ECHOT@||g' scripts/dotest.in > "$tdir/scripts/dotest"
chmod 0755 "$tdir"/scripts/runtest "$tdir"/scripts/dotest
install -m 0755 %SOURCE10 "$tdir/run"
install -m 0755 %SOURCE11 "$tdir/bin/gp2c-tests-module-build"
ln -s %_libdir/"$pari_soname" "$tdir/lib/libpari.so"
%endif

%files
%_bindir/gp2c*
%_docdir/%name/
%_datadir/%name/
%_mandir/man1/gp2c*
%license COPYING

%if !0%{?debug_build} && !0%{?asan_build}
%files tests
%_libexecdir/gp2c-tests/
%license COPYING
%endif

%changelog
