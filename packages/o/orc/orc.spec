#
# spec file for package orc
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2010 Dominique Leuenberger, Amsterdam, Netherlands.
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


Name:           orc
Version:        0.4.44
Release:        0
Summary:        The Oil Runtime Compiler
License:        BSD-3-Clause
Group:          Productivity/Multimedia/Other
URL:            https://gitlab.freedesktop.org/gstreamer/orc
Source:         https://gstreamer.freedesktop.org/src/orc/%{name}-%{version}.tar.xz
Source1:        orc-tests.run
Source99:       baselibs.conf
Patch0:         relax-tests.patch
BuildRequires:  fdupes
BuildRequires:  meson >= 0.47.0
BuildRequires:  pkgconfig
BuildRequires:  python3-hotdoc
BuildRequires:  pkgconfig(glib-2.0)
Provides:       %{name}-devel = %{version}

%description
Orc is a library and set of tools for compiling and executing very simple
programs that operate on arrays of data.  The “language” is a generic
assembly language that represents many of the features available in SIMD
architectures, including saturated addition and subtraction, and many
arithmetic operations.

%package -n liborc-0_4-0
Summary:        The Oil Runtime Compiler Library
Group:          System/Libraries

%description -n liborc-0_4-0
Orc is a library and set of tools for compiling and executing very simple
programs that operate on arrays of data.  The “language” is a generic
assembly language that represents many of the features available in SIMD
architectures, including saturated addition and subtraction, and many
arithmetic operations.

%package doc
Summary:        The Oil Runtime Compiler Library - Documentation
Group:          Documentation/HTML
BuildArch:      noarch

%description doc
Orc is a library and set of tools for compiling and executing very simple
programs that operate on arrays of data.  The “language” is a generic
assembly language that represents many of the features available in SIMD
architectures, including saturated addition and subtraction, and many
arithmetic operations.

%package tests
Summary:        Upstream testsuite for orc
Requires:       coreutils
Requires:       liborc-0_4-0 = %{version}-%{release}
Requires:       sed

%description tests
The upstream test suite for the orc library and its compiler. Run it against
the installed package with:

  /usr/libexec/orc-tests/run

It prints "SUMMARY: pass=N fail=N skip=N".

%prep
%autosetup -p1

%build
%meson \
	-Dorc-test=enabled \
	-Dexamples=disabled \
	-Dtests=enabled \
	%{nil}
%meson_build

%install
%meson_install
rm %{buildroot}%{_bindir}/orc-bugreport
rm %{buildroot}%{_libdir}/pkgconfig/orc-test-0.4.pc
%fdupes -s %{buildroot}%{_datadir}/doc/orc

install -d %{buildroot}%{_libexecdir}/orc-tests/bin
for t in test_accsadubl test-schro exec_opcodes_sys exec_parse \
         perf_opcodes_sys perf_parse memcpy_speed abi test-limits test_parse; do
  f=%{_vpath_builddir}/testsuite/$t
  test -x "$f" || { echo "missing test binary $t" >&2; exit 1; }
  install -m 0755 "$f" %{buildroot}%{_libexecdir}/orc-tests/bin/$t
done
for t in orc_test test2 test3; do
  f=%{_vpath_builddir}/testsuite/orcc/$t
  test -x "$f" || { echo "missing test binary $t" >&2; exit 1; }
  install -m 0755 "$f" %{buildroot}%{_libexecdir}/orc-tests/bin/$t
done
install -m 0644 testsuite/test.orc %{buildroot}%{_libexecdir}/orc-tests/test.orc
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/orc-tests/run
grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/orc-tests/run || \
  { echo '@LIBDIR@ missing from orc-tests run' >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|' %{buildroot}%{_libexecdir}/orc-tests/run

%check
# Disable testsuite for almost all arches, it's only stable on x86_64
%ifnarch aarch64 %{arm} %{ix86} ppc64le
%meson_test
%endif

%ldconfig_scriptlets -n liborc-0_4-0

%files
%{_bindir}/orcc
%{_includedir}/orc-0.4/
%{_libdir}/*.so
%{_libdir}/pkgconfig/orc-0.4.pc

%files doc
%{_datadir}/doc/orc/

%files -n liborc-0_4-0
%{_libdir}/liborc*-0.4.so.*

%files tests
%{_libexecdir}/orc-tests/

%changelog
