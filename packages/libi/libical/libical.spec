#
# spec file for package libical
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


%global flavor @BUILD_FLAVOR@%{nil}
%define sonum   4_0
%if "%{flavor}" == "glib"
%define name_ext -glib
%bcond_without glib
%else
%define name_ext %{nil}
%bcond_with glib
%endif
Name:           libical%{name_ext}
Version:        4.0.9
Release:        0
%if %{without glib}
Summary:        An Implementation of Basic iCAL Protocols
License:        LGPL-2.1-only OR MPL-2.0
Group:          Development/Libraries/C and C++
%else
Summary:        GObject wrapper for libical library
License:        LGPL-2.1-only OR MPL-2.0
Group:          Development/Libraries/C and C++
%endif
URL:            https://github.com/libical/libical
Source:         libical-%{version}.tar.xz
Source2:        baselibs.conf
Source3:        libical-tests.run
Patch6:         0006-libical-tests-installed-paths.patch
BuildRequires:  c++_compiler
BuildRequires:  cmake >= 3.20
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(icu-i18n)
%if %{with glib}
BuildRequires:  gi-docgen
BuildRequires:  vala
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(libical)
BuildRequires:  pkgconfig(libxml-2.0)
%if 0%{?suse_version} > 1500
BuildRequires:  python3
BuildRequires:  python3-gobject
%endif
%endif

%if %{without glib}
%description -n libical
Libical is an implementation of the IETF's iCalendar
calendaring and scheduling protocols (RFC 2445, 2446, and 2447). It
parses iCal components and provides a C API for manipulating the
component properties, parameters, and subcomponents.
%else

%description -n libical-glib
This package provides a GObject wrapper for libical library with support
for GObject Introspection.
%endif

%if %{without glib}
%package tests
Summary:        Upstream functional testsuite for libical
Requires:       cmake
Requires:       coreutils
Requires:       gawk
Requires:       grep
Requires:       sed

%description tests
This package contains the upstream libical CTest testsuite and the test
data it needs. Run it against the installed library with:

	%{_libexecdir}/libical-tests/run
%endif

%package -n libical%{sonum}
Summary:        An Implementation of Basic iCAL Protocols
Group:          System/Libraries
Provides:       libical = %{version}
Obsoletes:      libical < %{version}

%description -n libical%{sonum}
Libical is an implementation of the IETF's iCalendar
calendaring and scheduling protocols (RFC 2445, 2446, and 2447). It
parses iCal components and provides a C API for manipulating the
component properties, parameters, and subcomponents.

%package -n libical-devel
Summary:        Development files for libical, an implementation of basic iCAL protocols
Group:          Development/Libraries/C and C++
Requires:       libical%{sonum} = %{version}
# Typelib should be required, but might create a build cycle
# Requires:      typelib-1_0-libical%%{sonum} = %%{version}

%description -n libical-devel
Libical is an implementation of the IETF's iCalendar
Calendaring and Scheduling protocols. (RFC 2445, 2446, and 2447). It
parses iCal components and provides a C API for manipulating the
component properties, parameters, and subcomponents.

%package -n libical-doc
Summary:        Example source code for programs to use libical
Group:          Documentation/Other
BuildArch:      noarch

%description -n libical-doc
Libical is an implementation of the IETF's iCalendar
calendaring and scheduling protocols (RFC 2445, 2446, and 2447). It
parses iCal components and provides a C API for manipulating the
component properties, parameters, and subcomponents.

%package -n libical-glib%{sonum}
Summary:        GObject wrapper for libical library
Group:          System/Libraries
Provides:       libical-glib = %{version}
Obsoletes:      libical-glib < %{version}

%description -n libical-glib%{sonum}
This package provides a GObject wrapper for libical library with support
for GObject Introspection.

%package -n libical-glib-devel
Summary:        Development files for building against libical-glib
Group:          Development/Libraries/C and C++
Requires:       libical-glib%{sonum} = %{version}
Requires:       typelib-1_0-ICal-4_0 = %{version}
Requires:       typelib-1_0-ICalGLib-4_0 = %{version}

%description -n libical-glib-devel
Development files for building against libical-glib%{sonum}

%package -n libical-glib-doc
Summary:        Documentation files for libical-glib%{sonum}
Group:          Documentation/Other
BuildArch:      noarch

%description -n libical-glib-doc
Documentation files for %{name}%{sonum}

%package -n typelib-1_0-ICal-4_0
Summary:        Introspection bindings for libical
Group:          Development/Libraries/C and C++

%description -n typelib-1_0-ICal-4_0
This package provides the gobject-introspection bindings for libical.

%package -n typelib-1_0-ICalGLib-4_0
Summary:        Introspection bindings for the libical glib bindings
Group:          Development/Libraries/C and C++

%description -n typelib-1_0-ICalGLib-4_0
This package provides the gobject-introspection bindings for libical-glib.

%package -n vzic
Summary:        Timezone Database Files Converter
License:        GPL-2.0-or-later

%description -n vzic
vzic is a program to convert the IANA (formerly Olson) timezone database
files into VTIMEZONE files compatible with the iCalendar specification (RFC2445).

%prep
%autosetup -p1 -n libical-%{version}

%build
%cmake \
%if %{with glib}
  -DLIBICAL_GLIB=true \
  -DLIBICAL_GOBJECT_INTROSPECTION=true \
  -DLIBICAL_GLIB_VAPI=true \
  -DLIBICAL_BUILD_VZIC=true \
%else
  -DLIBICAL_GLIB=false \
  -DLIBICAL_GLIB_BUILD_DOCS=false \
  -DLIBICAL_GOBJECT_INTROSPECTION=false \
%endif
  -DLIBICAL_JAVA_BINDINGS=false \
  -DLIBICAL_BUILD_TESTING=true
%cmake_build

%if %{without glib}
# Build the test executables a second time with the test data and
# reference files pointing at the installed test data, so the
# libical-tests subpackage can run them outside the build tree.
cd ..
# Keep build paths out of the test binaries where the compiler supports
# -ffile-prefix-map (gcc >= 8); SLE-15 gcc 7 rejects it.
fw=
if printf 'int main(void){return 0;}\n' | cc -x c - -ffile-prefix-map="$PWD"=. -c -o /dev/null 2>/dev/null; then
  fw="-ffile-prefix-map=$PWD=."
fi
cmake -S . -B tests-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DCMAKE_C_FLAGS="-O2 $fw" \
  -DCMAKE_CXX_FLAGS="-O2 $fw" \
  -DCMAKE_SKIP_BUILD_RPATH:BOOL=ON \
  -DCMAKE_POLICY_VERSION_MINIMUM=3.5 \
  -DBUILD_SHARED_LIBS:BOOL=ON \
  -DLIBICAL_TEST_DATA_DIR=data \
  -DLIBICAL_TEST_ZONEINFO_DIR=data/zoneinfo \
  -DLIBICAL_TEST_REFDIR=data \
  -DLIBICAL_TEST_BINDIR=%{_libexecdir}/libical-tests/bin \
  -DLIBICAL_TEST_CMAKE_DIR=%{_libexecdir}/libical-tests \
  -DLIBICAL_GLIB=false \
  -DLIBICAL_GLIB_BUILD_DOCS=false \
  -DLIBICAL_GOBJECT_INTROSPECTION=false \
  -DLIBICAL_JAVA_BINDINGS=false \
  -DLIBICAL_BUILD_TESTING=true
cd tests-build
%cmake_build
%endif

%install
%cmake_install
%if %{without glib}
testsbuild="$PWD/tests-build"
tdir="%{buildroot}%{_libexecdir}/libical-tests"
install -d "$tdir/bin" "$tdir/data" "$tdir/libicalvcard"
# icalrecurtest is built only when time_t is not 32-bit
# (src/test/CMakeLists.txt gates it on NOT LIBICAL_ENABLE_MSVC_32BIT_TIME_T,
# which CMakeLists.txt sets when SIZEOF_TIME_T is 4); on i586 and armv7l it
# is absent and its tests are not registered, so install only what was built.
for t in regression parser recur icaltm_test testvcal process timezones \
         builtin_timezones icalrecurtest parser_ctrl vcf_leak \
         icaltime_fuzz icalcomponent_timefuzz icaltimezone_fuzz \
         vcard_construct vcard_encode; do
  if [ -x "$testsbuild/src/test/$t" ]; then
    install -m 0755 "$testsbuild/src/test/$t" "$tdir/bin/$t"
  fi
done
cp -a test-data/. "$tdir/data/"
rm -rf "$tdir/data/fuzz"* "$tdir/data/vcardfuzz"* \
       "$tdir/data/tzdata2025c" "$tdir/data/zoneinfo2025c" \
       "$tdir/data/zoneinfo2025c-pure" "$tdir/data/CMakeLists.txt"
rm -f "$tdir/data/outdir/.ignore"
printf 'Test output directory.\n' > "$tdir/data/outdir/README"
cp -a zoneinfo "$tdir/data/zoneinfo"
rm -f "$tdir/data/zoneinfo/zones.h"
cp src/test/icalrecur_test*.txt "$tdir/data/"
cp cmake/run_test.cmake "$tdir/"
install -m 0644 "$testsbuild/src/test/CTestTestfile.cmake" "$tdir/CTestTestfile.cmake"
install -m 0644 "$testsbuild/src/test/libicalvcard/CTestTestfile.cmake" "$tdir/libicalvcard/CTestTestfile.cmake"
grep -q "$testsbuild/src/test" "$tdir/CTestTestfile.cmake" || { echo "libical-tests: build path not in CTestTestfile" >&2; exit 1; }
sed -i -e "s|$testsbuild/src/test|%{_libexecdir}/libical-tests/bin|g" \
       -e "s|$testsbuild/bin|@TESTWORKDIR@|g" \
       -e 's| _BACKTRACE_TRIPLES "[^"]*"||g' \
       -e 's|^# Source directory: .*|# Source directory: libical-tests|' \
       "$tdir/CTestTestfile.cmake" "$tdir/libicalvcard/CTestTestfile.cmake"
if grep -q "$PWD" "$tdir/CTestTestfile.cmake" "$tdir/libicalvcard/CTestTestfile.cmake"; then
  echo "libical-tests: build path left in CTestTestfile" >&2
  exit 1
fi
# Every test binary the CTest files reference must have been installed.
for ref in $(grep -hE 'add_test\(|set_tests_properties\(' \
                 "$tdir/CTestTestfile.cmake" "$tdir/libicalvcard/CTestTestfile.cmake" \
             | grep -o "%{_libexecdir}/libical-tests/bin/[A-Za-z0-9_]*" \
             | sed 's#.*/##' | sort -u); do
  test -x "$tdir/bin/$ref" || {
    echo "libical-tests: CTestTestfile references missing test binary $ref" >&2
    exit 1
  }
done
install -m 0755 %{SOURCE3} "$tdir/run"
%endif
rm examples/CMakeLists.txt
%if %{with glib}
rm -r %{buildroot}%{_includedir}/libical/
rm -r %{buildroot}%{_libdir}/cmake/LibIcal
rm %{buildroot}%{_libdir}/libical.so*
rm %{buildroot}%{_libdir}/libical_cxx.so*
rm %{buildroot}%{_libdir}/libicalss.so*
rm %{buildroot}%{_libdir}/libicalss_cxx.so*
rm %{buildroot}%{_libdir}/libicalvcal.so*
rm %{buildroot}%{_libdir}/libicalvcard.so*
rm %{buildroot}%{_libdir}/pkgconfig/libical.pc
rm %{buildroot}%{_libdir}/pkgconfig/libicalss.pc
rm %{buildroot}%{_libdir}/pkgconfig/libicalvcal.pc
rm %{buildroot}%{_libdir}/pkgconfig/libicalvcard.pc
# install vzic
install -D -t %{buildroot}%{_bindir} build/bin/vzic
%endif

%if 0%{?suse_version} > 1500
%check
%ctest
%endif

%ldconfig_scriptlets -n %{name}%{sonum}

%if %{without glib}
%files tests
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libexecdir}/libical-tests/

%files -n %{name}%{sonum}
%doc README.md CHANGELOG.md CONTRIBUTORS.md
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libdir}/libical.so.*
%{_libdir}/libical_cxx.so.*
%{_libdir}/libicalss.so.*
%{_libdir}/libicalss_cxx.so.*
%{_libdir}/libicalvcal.so.*
%{_libdir}/libicalvcard.so.*

%files devel
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libdir}/libical.so
%{_libdir}/libical_cxx.so
%{_libdir}/libicalss.so
%{_libdir}/libicalss_cxx.so
%{_libdir}/libicalvcal.so
%{_libdir}/libicalvcard.so
%{_libdir}/pkgconfig/libical.pc
%{_libdir}/pkgconfig/libicalss.pc
%{_libdir}/pkgconfig/libicalvcal.pc
%{_libdir}/pkgconfig/libicalvcard.pc
%{_libdir}/cmake/LibIcal/
%{_includedir}/libical/

%files doc
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%doc examples/

%else

%files -n %{name}%{sonum}
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libdir}/libical-glib.so.*

%files devel
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libdir}/libical-glib.so
%{_libdir}/pkgconfig/libical-glib.pc
%dir %{_libexecdir}/libical
%{_libexecdir}/libical/ical-glib-src-generator
%{_includedir}/libical-glib/
%dir %{_datadir}/vala/vapi
%{_datadir}/vala/vapi/libical-glib.vapi
# This should really be in libical-devel
%{_datadir}/gir-1.0/ICal-4.0.gir
%{_datadir}/gir-1.0/ICalGLib-4.0.gir

%files doc
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_datadir}/doc/libical-glib

%files -n typelib-1_0-ICal-4_0
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libdir}/girepository-1.0/ICal-4.0.typelib

%files -n typelib-1_0-ICalGLib-4_0
%license LICENSE.txt LICENSES/LGPL-2.1-only.txt LICENSES/MPL-2.0.txt
%{_libdir}/girepository-1.0/ICalGLib-4.0.typelib

%files -n vzic
%license LICENSES/GPL-2.0-or-later.txt
%doc vzic/README.md
%{_bindir}/vzic
%endif

%changelog
