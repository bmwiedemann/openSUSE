#
# spec file for package libjansson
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


%define lname   libjansson4
Name:           libjansson
Version:        2.15.1
Release:        0
Summary:        C library for encoding, decoding and manipulating JSON data
License:        MIT
Group:          Development/Libraries/C and C++
URL:            https://digip.org/jansson/
#Git-Clone:     git://github.com/akheron/jansson
Source0:        https://github.com/akheron/jansson/releases/download/v%{version}/jansson-%{version}.tar.bz2
Source1:        baselibs.conf
Source2:        https://github.com/akheron/jansson/releases/download/v%{version}/jansson-%{version}.tar.bz2.asc
Source3:        %{name}.keyring
Source4:        libjansson-tests-run
Source5:        libjansson.rpmlintrc
BuildRequires:  pkgconfig

%description
Jansson is a C library for encoding, decoding and manipulating JSON data.
It features:
 * Simple and intuitive API and data model
 * Comprehensive documentation
 * No dependencies on other libraries
 * Full Unicode support (UTF-8)
 * Extensive test suite

%package -n %{lname}
Summary:        C library for encoding, decoding and manipulating JSON data
Group:          Development/Libraries/C and C++

%description -n %{lname}
Jansson is a C library for encoding, decoding and manipulating JSON data.
It features:
 * Simple and intuitive API and data model
 * Comprehensive documentation
 * No dependencies on other libraries
 * Full Unicode support (UTF-8)
 * Extensive test suite

%package devel
Summary:        Development files for libjansson
Group:          Development/Libraries/C and C++
Requires:       %{lname} = %{version}

%description devel
Jansson is a C library for encoding, decoding and manipulating JSON data.
It features:
 * Simple and intuitive API and data model
 * Comprehensive documentation
 * No dependencies on other libraries
 * Full Unicode support (UTF-8)
 * Extensive test suite

%package tests
Summary:        Upstream testsuite for jansson
Requires:       %{lname} = %{version}-%{release}
Requires:       binutils
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       sed

%description tests
The upstream test suite for jansson, built from the same sources as the
library. It runs the API tests and the JSON parsing and formatting test
data against the installed libjansson.

Run %{_libexecdir}/libjansson-tests/run to execute the suite. The last
line printed is "SUMMARY: pass=N fail=N skip=N".

%prep
%setup -q -n jansson-%{version}

%build
cp -a . %{_builddir}/jansson-%{version}-tests
%configure --disable-static
%make_build
# Build the test programs without a build-tree RPATH in a separate tree,
# so the -tests subpackage can run them against the installed library.
(
  cd %{_builddir}/jansson-%{version}-tests
  export CFLAGS="${CFLAGS:-%{optflags}} -g0"
  export CXXFLAGS="${CXXFLAGS:-%{optflags}} -g0"
  %configure --disable-static
  grep -q '^hardcode_libdir_flag_spec=' libtool || \
    { echo "hardcode_libdir_flag_spec not in libtool" >&2; exit 1; }
  sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=|' libtool
  %make_build
  %make_build check TESTS=
  for t in test/suites/api/test_* test/bin/json_process; do
      case "$t" in
          *.c|*.o) continue ;;
      esac
      [ -x "$t" ] && strip --strip-unneeded "$t"
  done
)

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print

testsdir=%{buildroot}%{_libexecdir}/libjansson-tests
tb=%{_builddir}/jansson-%{version}-tests
install -d "$testsdir/test/bin" "$testsdir/test/scripts" \
    "$testsdir/test/suites/api" "$testsdir/src"
install -m 0755 "$tb/test/run-suites" "$testsdir/test/run-suites"
install -m 0644 "$tb/test/scripts/run-tests.sh" "$testsdir/test/scripts/run-tests.sh"
install -m 0644 "$tb/test/scripts/valgrind.sh" "$testsdir/test/scripts/valgrind.sh"
for s in valid invalid invalid-unicode; do
    cp -a "$tb/test/suites/$s" "$testsdir/test/suites/"
done
for f in run check-exports; do
    install -m 0755 "$tb/test/suites/api/$f" "$testsdir/test/suites/api/$f"
done
install -m 0644 "$tb"/test/suites/api/*.c "$testsdir/test/suites/api/"
for t in test_array test_chaos test_chaos_realloc test_copy test_dump \
         test_dump_callback test_equal test_fixed_size test_load \
         test_load_callback test_loadb test_memory_funcs \
         test_memory_funcs_realloc test_number test_object test_pack \
         test_simple test_sprintf test_unpack test_version; do
    install -m 0755 "$tb/test/suites/api/$t" "$testsdir/test/suites/api/$t"
done
install -m 0755 "$tb/test/bin/json_process" "$testsdir/test/bin/json_process"
install -m 0644 "$tb/jansson_private_config.h" "$testsdir/jansson_private_config.h"
install -m 0644 "$tb/src/jansson.def" "$testsdir/src/jansson.def"
install -m 0755 %{_sourcedir}/libjansson-tests-run "$testsdir/run"
grep -q '@LIBDIR@' "$testsdir/run" || \
    { echo "@LIBDIR@ not in run" >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|' "$testsdir/run"
f="$testsdir/test/suites/api/check-exports"
grep -q '^SOFILE=' "$f" || { echo "SOFILE= not in $f" >&2; exit 1; }
sed -i 's|^SOFILE=.*|SOFILE="%{_libdir}/libjansson.so.4"|' "$f"

%check
make check

%post -n %{lname} -p /sbin/ldconfig
%postun -n %{lname} -p /sbin/ldconfig

%files -n %{lname}
%{_libdir}/libjansson.so.4*

%files devel
%{_includedir}/jansson.h
%{_includedir}/jansson_config.h
%{_libdir}/libjansson.so
%{_libdir}/pkgconfig/jansson.pc

%files tests
%dir %{_libexecdir}/libjansson-tests
%{_libexecdir}/libjansson-tests/run
%{_libexecdir}/libjansson-tests/jansson_private_config.h
%{_libexecdir}/libjansson-tests/src
%{_libexecdir}/libjansson-tests/test

%changelog
