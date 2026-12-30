#
# spec file for package zbar
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2010 Carlos Goncalves <cgoncalves@opensuse.org>.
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


%define sover   0
%define libname lib%{name}%{sover}
Name:           zbar
Version:        0.23.95
Release:        0
Summary:        Bar code reader
License:        LGPL-2.1-or-later
URL:            https://github.com/mchehab/zbar
Source0:        https://github.com/mchehab/zbar/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        zbar-tests-run
Source98:       baselibs.conf
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  libjpeg-devel
BuildRequires:  meson
BuildRequires:  pkgconfig >= 0.9.0
BuildRequires:  xmlto
BuildRequires:  xvfb-run
BuildRequires:  pkgconfig(GraphicsMagickWand)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libv4l2)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xv)
%lang_package

%description
ZBar reads bar codes from various sources, such as video streams,
image files and raw intensity sensors. It supports many symbologies
(types of bar codes) including EAN-13/UPC-A, UPC-E, EAN-8, Code 128,
Code 39, Interleaved 2 of 5 and QR Code.

It can be used through the standalone GUI and command-line programs,
or integrated by other programs through a library.

%package -n %{libname}
Summary:        Bar code reading library

%description -n %{libname}
ZBar reads bar codes from various sources, such as video streams,
image files and raw intensity sensors. It supports many symbologies
(types of bar codes) including EAN-13/UPC-A, UPC-E, EAN-8, Code 128,
Code 39, Interleaved 2 of 5 and QR Code.

This package provides the ZBar library.

%package -n lib%{name}-devel
Summary:        Development environment for the ZBar library
Requires:       %{libname} = %{version}

%description -n lib%{name}-devel
This package contains all necessary include files, libraries,
configuration files and development tools needed to compile and link
applications using the zbar library.

%package -n python3-zbar
Summary:        Python3 module for ZBar

%description -n python3-zbar
This package contains the module to use ZBar from python3.

%if ! 0%{?debug_build} && ! 0%{?asan_build}
%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       bash
Requires:       coreutils
Requires:       grep
# spec-cleaner: keep Requires: perl (--perl explodes it into perl(module) requires)
Requires:       perl
Requires:       python3
Requires:       sed

%description tests
Upstream functional and decoding tests for %{name}. Install the %{name}
and %{name}-tests packages and run %{_libexecdir}/zbar-tests/run to test
the installed tools and library.
%endif

%prep
%autosetup -p1

%build
%meson \
  -Djava=disabled \
  -Dqt=false \
  %{nil}

%meson_build

%check
xvfb-run -a %{_bindir}/meson test -C %{_vpath_builddir} --print-errorlogs

%install
%meson_install
find %{buildroot} -name "*.la"  -or -name "*.a" | xargs rm -f
rm -rf %{buildroot}%{_datadir}/doc/zbar-%{version}/
rm -f %{buildroot}%{_docdir}/zbar/{COPYING,LICENSE.md,INSTALL.md}

%if ! 0%{?debug_build} && ! 0%{?asan_build}
# Install the upstream test programs and data for the -tests subpackage.
td=%{_vpath_builddir}
t=%{buildroot}%{_libexecdir}/zbar-tests
install -d "$t/bin" "$t/examples"
for b in test_decode test_convert test_cpp_img test_jpeg; do
	install -m 0755 "$td/test/$b" "$t/bin/"
done
cp -a examples/*.png examples/sha1sum "$t/examples/"
install -m 0755 "$td/test/test_examples.sh" "$t/test_examples.sh"
grep -q '^DIR=' "$t/test_examples.sh" || { echo "DIR= not in test_examples.sh" >&2; exit 1; }
sed -i 's|^DIR=.*|DIR="%{_libexecdir}/zbar-tests"|' "$t/test_examples.sh"
grep -q '^ZBARIMG=' "$t/test_examples.sh" || { echo "ZBARIMG= not in test_examples.sh" >&2; exit 1; }
sed -i 's|^ZBARIMG=.*|ZBARIMG="%{_bindir}/zbarimg --nodbus"|' "$t/test_examples.sh"
install -m 0755 test/barcodetest.py "$t/barcodetest.py"
grep -q '^#!/usr/bin/env python$' "$t/barcodetest.py" || { echo "unexpected barcodetest.py shebang" >&2; exit 1; }
sed -i '1s|^#!/usr/bin/env python$|#!/usr/bin/python3|' "$t/barcodetest.py"
install -m 0755 %{SOURCE1} "$t/run"
sed -i -e 's|@BINDIR@|%{_bindir}|' -e 's|@LIBDIR@|%{_libdir}|' "$t/run"
%endif

%find_lang %{name}
# Lets wait for review first
rm -rf %{buildroot}%{_sysconfdir}/dbus-1/system.d/org.linuxtv.Zbar.conf

%ldconfig_scriptlets -n %{libname}

%files
%dir %{_datadir}/doc/zbar
%{_datadir}/doc/zbar/*
%{_bindir}/zbarimg
%{_bindir}/zbarcam
%{_mandir}/man1/*

%files lang -f %{name}.lang

%files -n %{libname}
%{_libdir}/libzbar.so.%{sover}*

%files -n lib%{name}-devel
%doc HACKING.md TODO.md
%dir %{_includedir}/%{name}
%{_includedir}/zbar.h
%{_includedir}/zbar/Exception.h
%{_includedir}/zbar/Symbol.h
%{_includedir}/zbar/Image.h
%{_includedir}/zbar/Scanner.h
%{_includedir}/zbar/Decoder.h
%{_includedir}/zbar/ImageScanner.h
%{_includedir}/zbar/Video.h
%{_includedir}/zbar/Window.h
%{_includedir}/zbar/Processor.h
%{_libdir}/libzbar.so
%{_libdir}/pkgconfig/zbar.pc

%files -n python3-zbar
%{python3_sitearch}/*.so

%if ! 0%{?debug_build} && ! 0%{?asan_build}
%files tests
%dir %{_libexecdir}/zbar-tests
%dir %{_libexecdir}/zbar-tests/bin
%dir %{_libexecdir}/zbar-tests/examples
%{_libexecdir}/zbar-tests/run
%{_libexecdir}/zbar-tests/test_examples.sh
%{_libexecdir}/zbar-tests/barcodetest.py
%{_libexecdir}/zbar-tests/bin/*
%{_libexecdir}/zbar-tests/examples/*
%endif

%changelog
