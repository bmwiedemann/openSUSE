#
# spec file for package inih
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2020 Matthias Bach <marix@marix.org>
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


Name:           inih
Version:        63
Release:        0
Summary:        Simple .INI file parser in C, good for embedded systems
License:        BSD-3-Clause
Group:          Development/Libraries/C and C++
URL:            https://github.com/benhoyt/inih
Source:         https://github.com/benhoyt/inih/archive/r%{version}.tar.gz#/inih-r%{version}.tar.gz
Source1:        inih-tests-run.sh
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  pkgconfig

%description
INI Not Invented Here is a simple parser for .INI files written in C and mostly
compatible with Python's ConfigParser.

%package -n libinih0
Summary:        INIH dynamic libary files
Group:          System/Libraries

%description -n libinih0
INI Not Invented Here is a simple parser for .INI files written in C and mostly
compatible with Python's ConfigParser.

This package provides the library for use at runtime by applications using INIH.

%package -n libinih-devel
Summary:        Development files for INIH
Group:          Development/Libraries/C and C++
Requires:       libinih0 = %{version}

%description -n libinih-devel
INI Not Invented Here is a simple parser for .INI files written in C and mostly
compatible with Python's ConfigParser.

This package provides the development headers for INIH including the C++ bindings.

%package tests
Summary:        Upstream testsuite for inih
Group:          Development/Libraries/C and C++
Requires:       coreutils
Requires:       diffutils
Requires:       libinih0 = %{version}-%{release}

%description tests
The upstream functional test suite for inih. It parses a set of .ini
files with the parser built with the various compile-time options and
compares the output with the reference output shipped by upstream.

Run the tests with:
  %{_libexecdir}/inih-tests/run

%prep
%setup -q -n %{name}-r%{version}

%build
%meson -Ddefault_library=shared -Ddistro_install=true -Dwith_INIReader=true
%meson_build

%check
cd tests
bash -e ./unittest.sh
cd ../examples
bash -e cpptest.sh

%install
%meson_install

# The meson test executables are built during the build step but meson
# does not install them. Ship them with their reference output and
# fixtures, plus a runner that compares the output with the reference.
srcdir=%{_builddir}/%{name}-r%{version}
builddir=$srcdir/%{_vpath_builddir}
tdir=%{buildroot}%{_libexecdir}/inih-tests
install -d "$tdir/bin" "$tdir/tests" "$tdir/examples"

for exe in "$builddir"/tests/unittest_*; do
    [ -f "$exe" ] && [ -x "$exe" ] || continue
    name=${exe##*/}
    base=$srcdir/tests/baseline_${name#unittest_}.txt
    [ -f "$base" ] || { echo "missing baseline for $name" >&2; exit 1; }
    install -m 0755 "$exe" "$tdir/bin/$name"
    strip --strip-unneeded "$tdir/bin/$name"
    echo "tests/baseline_${name#unittest_}.txt bin/$name" >> "$tdir/tests.list"
done

for exe in "$builddir"/examples/unittest_*; do
    [ -f "$exe" ] && [ -x "$exe" ] || continue
    name=${exe##*/}
    [ "$name" = unittest_INIReaderExample ] || { echo "unexpected example test $name" >&2; exit 1; }
    install -m 0755 "$exe" "$tdir/bin/$name"
    strip --strip-unneeded "$tdir/bin/$name"
    echo "examples/cpptest.txt bin/$name" >> "$tdir/tests.list"
done

cp "$srcdir"/tests/baseline_*.txt "$tdir/tests/"
cp "$srcdir"/tests/*.ini "$tdir/tests/"
cp "$srcdir"/examples/cpptest.txt "$tdir/examples/"
cp "$srcdir"/examples/test.ini "$tdir/examples/"
install -m 0755 "$srcdir/tests/runtest.sh" "$tdir/runtest.sh"
install -m 0755 %{SOURCE1} "$tdir/run"

want=$(meson test -C "$builddir" --list | wc -l)
got=$(wc -l < "$tdir/tests.list")
[ "$want" -eq "$got" ] || { echo "installed $got of $want meson tests" >&2; exit 1; }

%post -n libinih0 -p /sbin/ldconfig
%postun -n libinih0 -p /sbin/ldconfig

%files -n libinih0
%{_libdir}/libinih.so.*
%{_libdir}/libINIReader.so.*
%license LICENSE.txt

%files -n libinih-devel
%{_includedir}/ini.h
%{_includedir}/INIReader.h
%{_libdir}/libinih.so
%{_libdir}/libINIReader.so
%{_libdir}/pkgconfig/inih.pc
%{_libdir}/pkgconfig/INIReader.pc
%doc README.md
%license LICENSE.txt

%files tests
%dir %{_libexecdir}/inih-tests
%dir %{_libexecdir}/inih-tests/bin
%dir %{_libexecdir}/inih-tests/tests
%dir %{_libexecdir}/inih-tests/examples
%{_libexecdir}/inih-tests/run
%{_libexecdir}/inih-tests/runtest.sh
%{_libexecdir}/inih-tests/tests.list
%{_libexecdir}/inih-tests/bin/*
%{_libexecdir}/inih-tests/tests/*
%{_libexecdir}/inih-tests/examples/*
%license LICENSE.txt

%changelog
