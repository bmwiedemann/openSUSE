#
# spec file for package libraw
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


%define debug_build   0
%define asan_build    0

%define tar_name LibRaw
%define lver    25
%define lname	libraw%{lver}
Name:           libraw
Version:        0.22.3
Release:        0
Summary:        Library for reading RAW files obtained from digital photo cameras
License:        CDDL-1.0 OR LGPL-2.1-only
Group:          Development/Libraries/C and C++
URL:            https://www.libraw.org/
#Git-Clone:	git://github.com/LibRaw/LibRaw
Source0:        https://www.libraw.org/data/%tar_name-%version.tar.gz
Source1:        baselibs.conf
# CVE-2026-135167: a heap out-of-bounds read vulnerability in HuffTable:len() [bsc#1291640]
Patch1:         libraw-CVE-2026-135167.patch
# CVE-2026-135177: an out-of-bounds read vulnerability in LibRaw:pentax_4shot_load_raw() [bsc#1291641]
Patch2:         libraw-CVE-2026-135177.patch
# CVE-2026-150718: Denial of Service via null pointer dereference in CR3 parser [bsc#1296119]
Patch3:         libraw-CVE-2026-150718.patch
# CVE-2026-150694: Denial of service via out-of-bounds write in Canon CR3 decoder [bsc#1296121]
Patch4:         libraw-CVE-2026-150694.patch
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  libjpeg-devel
BuildRequires:  liblcms2-devel
BuildRequires:  libtool
BuildRequires:  pkgconfig
# zlib for deflate DNG support
BuildRequires:  zlib-devel

%description
LibRaw is a library for reading RAW files obtained from digital photo
cameras (CRW/CR2, NEF, RAF, DNG, and others).

LibRaw is based on the source codes of the dcraw utility, where part of
drawbacks have already been eliminated and part will be fixed in future.

%package tools
Summary:        Tools for reading RAW files obtained from digital photo cameras
Group:          Productivity/Graphics/Other

%description tools
LibRaw is a library for reading RAW files obtained from digital photo
cameras (CRW/CR2, NEF, RAF, DNG, and others).

LibRaw is based on the source codes of the dcraw utility, where part of
drawbacks have already been eliminated and part will be fixed in future.

%package -n %lname
Summary:        Library for reading RAW files obtained from digital photo cameras
Group:          System/Libraries

%description -n %lname
LibRaw is a library for reading RAW files obtained from digital photo
cameras (CRW/CR2, NEF, RAF, DNG, and others).

LibRaw is based on the source codes of the dcraw utility, where part of
drawbacks have already been eliminated and part will be fixed in future.

%package devel
Summary:        Development files for libraw
Group:          Development/Libraries/C and C++
Requires:       %lname = %version

%description devel
LibRaw is a library for reading RAW files obtained from digital photo
cameras (CRW/CR2, NEF, RAF, DNG, and others).

LibRaw is based on the source codes of the dcraw utility, where part of
drawbacks have already been eliminated and part will be fixed in future.

%package devel-static
Summary:        Library for reading RAW files obtained from digital photo cameras
Group:          Development/Libraries/C and C++
Requires:       %name-devel = %version

%description devel-static
LibRaw is a library for reading RAW files obtained from digital photo
cameras (CRW/CR2, NEF, RAF, DNG, and others).

LibRaw is based on the source codes of the dcraw utility, where part of
drawbacks have already been eliminated and part will be fixed in future.

This package contains static libraries that applications can use to build
against LibRaw. LibRaw does not provide dynamic libraries.

%prep
%setup -q -n %{tar_name}-%{version}
sed -i 's/\r$//' src/decoders/crx.cpp
%autopatch -p1

%build
%global _lto_cflags %{_lto_cflags} -ffat-lto-objects
%if %{debug_build}
export CXXFLAGS="$CXXFLAGS -O0"
%endif
autoreconf -fi
%configure
%if %{asan_build}
sed -i -e 's/\(^CXXFLAGS =.*\)/\1 -fsanitize=address/' \
       -e 's/\(^LIBS =.*\)/\1 -lasan/' \
       Makefile
%endif
make %{?_smp_mflags}

%install
find doc -type f -name "*.html" -exec chmod a-x "{}" "+"
mv doc manual
# The source tree has these with execute permissions for some reason
chmod -x Changelog.txt LICENSE.CDDL LICENSE.LGPL COPYRIGHT
chmod -x manual/index.html
# The Libraries
%make_install
find %buildroot -type f -name "*.la" -delete -print
# duplicated files
rm -rf %buildroot%_datadir/doc
%fdupes %buildroot/%_libdir

%post   -n %lname -p /sbin/ldconfig
%postun -n %lname -p /sbin/ldconfig

%files tools
%_bindir/*

%files devel
%doc Changelog.txt
%license COPYRIGHT LICENSE.CDDL LICENSE.LGPL
%doc manual
%_includedir/%name/
%_libdir/pkgconfig/*.pc
%_libdir/libraw.so
%_libdir/libraw_r.so

%files -n %lname
%_libdir/libraw.so.%{lver}*
%_libdir/libraw_r.so.%{lver}*

%files devel-static
%_libdir/libraw.a
%_libdir/libraw_r.a

%changelog
