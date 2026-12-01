#
# spec file for package libXpm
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


%define lname	libXpm4
# The test suite needs ncompress for the .Z pixmap cases. Run the tests
# only on Tumbleweed and Factory (suse_version >= 1699); all SLE, Leap
# and SLFO builds stay unchanged. ncompress is missing for i586 in
# Factory, so the i586 skip is arch-wide: Tumbleweed and Factory i586
# share one expansion and both run the suite without the .Z cases.
%if 0%{?is_opensuse} && 0%{?suse_version} >= 1699
%define with_unit_tests 1
%endif
Name:           libXpm
Version:        3.5.20
Release:        0
Summary:        X Pixmap image file format library
License:        MIT
Group:          Development/Libraries/C and C++
URL:            https://xorg.freedesktop.org/
#Git-Clone:	git://anongit.freedesktop.org/xorg/lib/libXpm
#Git-Web:	http://cgit.freedesktop.org/xorg/lib/libXpm/
Source:         https://xorg.freedesktop.org/releases/individual/lib/%{name}-%{version}.tar.xz
Source1:        https://xorg.freedesktop.org/releases/individual/lib/%{name}-%{version}.tar.xz.sig
Source2:        libXpm.keyring
Source9:        baselibs.conf
BuildRequires:  /usr/bin/gzip
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
%if 0%{?with_unit_tests}
%ifnarch %{ix86}
BuildRequires:  ncompress
%endif
%endif

BuildRequires:  pkgconfig
%if 0%{?with_unit_tests}
BuildRequires:  pkgconfig(glib-2.0)
%endif
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xextproto)
BuildRequires:  pkgconfig(xorg-macros) >= 1.8
BuildRequires:  pkgconfig(xproto) >= 7.0.17
BuildRequires:  pkgconfig(xt)

%description
libXpm facilitates working with XPM (X PixMap), a format for
storing/retrieving X pixmaps to/from files.

%package -n %{lname}
Summary:        X Pixmap image file format library
Group:          System/Libraries
# Invokes 'gzip' and 'uncompress' at runtime.
Requires:       /usr/bin/gzip
Requires:       /usr/bin/uncompress
# 'compress' (ncompress package) is not available on SLE
Suggests:       /usr/bin/compress

%description -n %{lname}
libXpm facilitates working with XPM (X PixMap), a format for
storing/retrieving X pixmaps to/from files.

%package devel
Summary:        Development files for the X Pixmap image file format library
Group:          Development/Libraries/C and C++
Requires:       %{lname} = %{version}
# O/P added for 12.2
Provides:       xorg-x11-libXpm-devel = 7.6_%{version}-%{release}
Obsoletes:      xorg-x11-libXpm-devel < 7.6_%{version}-%{release}

%description devel
libXpm facilitates working with XPM (X PixMap), a format for
storing/retrieving X pixmaps to/from files.

This package contains the development headers for the library found
in %{lname}.

%package tools
Summary:        Conversion utilities for X Pixmap (XPM) files
# O/P added for 12.2
Group:          Productivity/Graphics/Convertors
Provides:       xorg-x11-libXpm = 7.6_%{version}-%{release}
Obsoletes:      xorg-x11-libXpm < 7.6_%{version}-%{release}

%description tools
The spxm tool converts XPM1/XPM2 files to XPM version 3.
The cxpm tool will check whether an XPM file is correct or not with
regard to its format.

%prep
%autosetup -p1
%if 0%{?with_unit_tests}
%ifarch %{ix86}
# ncompress is missing for i586 in Factory. The skip is arch-wide
# because Tumbleweed and Factory i586 share one expansion. Drop the .Z
# test data and compile out the .Z writer checks; the library keeps its
# XPM_PATH_COMPRESS support.
grep -q 'compress -f pixmaps' test/Makefile.am || {
  echo 'compress lines not found in test/Makefile.am'
  exit 1
}
sed -i '/compress -f pixmaps/d' test/Makefile.am
grep -q '#ifdef XPM_PATH_COMPRESS' test/XpmWrite.c || {
  echo 'XPM_PATH_COMPRESS checks not found in test/XpmWrite.c'
  exit 1
}
sed -i 's/^#ifdef XPM_PATH_COMPRESS$/#if 0/' test/XpmWrite.c
%endif
%endif

%build
autoreconf -fi
export XPM_PATH_COMPRESS=%{_bindir}/compress
%if 0%{?with_unit_tests}
%configure --disable-static --enable-unit-tests
%else
%configure --disable-static
%endif
%make_build

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print

%if 0%{?with_unit_tests}
%check
%make_build check
%endif

%post -n %{lname} -p /sbin/ldconfig
%postun -n %{lname} -p /sbin/ldconfig

%files -n %{lname}
%license COPYING
%{_libdir}/libXpm.so.4*

%files devel
%{_includedir}/X11/*
%{_libdir}/libXpm.so
%{_libdir}/pkgconfig/xpm.pc
%{_mandir}/man3/*.3%{?ext_man}

%files tools
%{_bindir}/cxpm
%{_bindir}/sxpm
%{_mandir}/man1/cxpm.1%{?ext_man}
%{_mandir}/man1/sxpm.1%{?ext_man}

%changelog
