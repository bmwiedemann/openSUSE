#
# spec file for package potrace
#
# Copyright (c) 2024 SUSE LLC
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


Name:           potrace
Version:        1.16
Release:        0
Summary:        Utility for Tracing a Bitmap to Scalable Outline Image
License:        GPL-2.0-or-later
Group:          Productivity/Graphics/Convertors
URL:            http://potrace.sourceforge.net/
Source:         http://potrace.sourceforge.net/download/%{version}/%{name}-%{version}.tar.gz
Source1:        potrace-tests-run
Patch1:         potrace_configure_chg_for_lto.patch
BuildRequires:  libtool
BuildRequires:  zlib-devel
Provides:       bitmap_tracing

%description
Potrace is a utility for tracing a bitmap, which means, transforming a
bitmap into a smooth, scalable image.  The input is a bitmap (PBM, PGM,
PPM, or BMP), and the default output is one of several vector file
formats.  A typical use is to create EPS files from scanned data, such
as company or university logos, handwritten notes, etc. The resulting
image is not "jaggy" like a bitmap, but smooth. It can then be rendered
at any resolution.

%package -n libpotrace0
Summary:        Library for Tracing a Bitmap to Scalable Outline Image
Group:          System/Libraries

%description -n libpotrace0
Potrace is a utility for tracing a bitmap, which means, transforming a
bitmap into a smooth, scalable image.  The input is a bitmap (PBM, PGM,
PPM, or BMP), and the default output is one of several vector file
formats.  A typical use is to create EPS files from scanned data, such
as company or university logos, handwritten notes, etc. The resulting
image is not "jaggy" like a bitmap, but smooth. It can then be rendered
at any resolution.

%package devel
Summary:        Library Development Files for Tracing a Bitmap to Scalable Outline Image
Group:          Development/Languages/C and C++
Requires:       %{name} = %{version}

%description devel
Potrace is a utility for tracing a bitmap, which means, transforming a
bitmap into a smooth, scalable image.  The input is a bitmap (PBM, PGM,
PPM, or BMP), and the default output is one of several vector file
formats.  A typical use is to create EPS files from scanned data, such
as company or university logos, handwritten notes, etc. The resulting
image is not "jaggy" like a bitmap, but smooth. It can then be rendered
at any resolution.

%package tests
Summary:        Upstream testsuite for potrace
Group:          Productivity/Graphics/Convertors
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       ghostscript
Requires:       grep
Requires:       sed

%description tests
The upstream potrace testsuite. It runs the potrace and mkbitmap test
scripts against the installed programs and compares their output with
the reference data shipped by the project. Run it with:
%{_libexecdir}/potrace-tests/run

%prep
%autosetup -p1

%build
%define warn_flags -Wall -Wstrict-prototypes -Wpointer-arith -Wformat-security
export CFLAGS="%{optflags} %{warn_flags} -fPIE"
export LDFLAGS="-pie"
%ifarch s390x
# clang on s390x does not support -fstack-protector from the default optflags
# (undefined reference to `__stack_chk_guard')
export CFLAGS="${CFLAGS/-fstack-protector /}"
%endif
# clang does not support that yet...
export CFLAGS="${CFLAGS/-fstack-clash-protection /}"
autoreconf -fvi
%configure\
	--docdir=%{_docdir}/%{name}\
	--with-libpotrace\
	--disable-static
%make_build
# Build the upstream check programs for the -tests package without
# running the testsuite; the build-time check still runs it unchanged.
%make_build -C check pgmdiff checkbin CFLAGS="%{optflags} -g0"

%install
%if 0%{?suse_version} > 1110
%make_install
%else
%make_install
%endif
cp -a AUTHORS ChangeLog COPYING NEWS README %{buildroot}%{_docdir}/%{name}/
rm %{buildroot}%{_libdir}/*.*a

testdir=%{buildroot}%{_libexecdir}/potrace-tests
mkdir -p "$testdir/data"
for f in input-check.sh backend-check.sh potrace-check.sh postscript-check.sh pdf-check.sh mkbitmap-check.sh mkbitmap-input-check.sh binary-check.sh missing.sh; do
    test -f "check/$f" || { echo "check/$f missing" >&2; exit 1; }
    install -m 0755 "check/$f" "$testdir/$f"
done
for f in pgmdiff checkbin; do
    test -x "check/$f" || { echo "check/$f missing" >&2; exit 1; }
    install -m 0755 "check/$f" "$testdir/$f"
    strip --strip-unneeded "$testdir/$f"
done
install -m 0644 check/data/* "$testdir/data/"
install -m 0755 %{SOURCE1} "$testdir/run"
sed -i 's|@BINDIR@|%{_bindir}|g' "$testdir/run"
if grep -q '@BINDIR@' "$testdir/run"; then
    echo "@BINDIR@ not substituted in the runner" >&2
    exit 1
fi

%check
%make_build check

%post -n libpotrace0 -p /sbin/ldconfig
%postun -n libpotrace0 -p /sbin/ldconfig

%files
%{_bindir}/*
%doc %{_docdir}/%{name}
%{_mandir}/man?/*%{ext_man}

%files -n libpotrace0
%{_libdir}/*.so.*

%files devel
%{_includedir}/*.h
%{_libdir}/*.so

%files tests
%dir %{_libexecdir}/potrace-tests
%dir %{_libexecdir}/potrace-tests/data
%{_libexecdir}/potrace-tests/run
%{_libexecdir}/potrace-tests/*-check.sh
%{_libexecdir}/potrace-tests/missing.sh
%{_libexecdir}/potrace-tests/pgmdiff
%{_libexecdir}/potrace-tests/checkbin
%{_libexecdir}/potrace-tests/data/*

%changelog
