#
# spec file for package libdevil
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


# SONAME Version tags (*.so.$NUM)
%define libIL 1
Name:           libdevil
Version:        1.8.0
Release:        0
Summary:        A cross-platform image library
License:        LGPL-2.1-only
URL:            http://openil.sourceforge.net/
Source:         http://sourceforge.net/projects/openil/files/DevIL/1.8.0/DevIL-%{version}.tar.gz
# PATCH-FIX-UPSTREAM libdevil-soversion.patch https://github.com/DentonW/DevIL/commit/1763633e5f7a -- set SOVERSION 1 on IL, ILU and ILUT
Patch0:         libdevil-soversion.patch
# PATCH-FIX-OPENSUSE libdevil-ilur.patch -- build and install ilur, which upstream's CMake build leaves out
Patch1:         libdevil-ilur.patch
# PATCH-FIX-UPSTREAM libdevil-c++17.patch https://github.com/DentonW/DevIL/pull/109 -- drop 'register', removed in C++17
Patch3:         libdevil-c++17.patch
# PATCH-FIX-OPENSUSE DevIL-1.7.8-return-random-data.patch -- return a value from two int ilur helpers (-Werror=return-type)
Patch4:         DevIL-1.7.8-return-random-data.patch
# PATCH-FIX-OPENSUSE libdevil-openexr3.patch -- use uint64_t instead of Imf::Int64 for OpenEXR 3
Patch5:         libdevil-openexr3.patch
# PATCH-FIX-OPENSUSE libdevil-openexr-pkgconfig.patch -- find OpenEXR 3 via pkg-config, the bundled
# FindOpenEXR only knows the OpenEXR 1/2 layout
Patch6:         libdevil-openexr-pkgconfig.patch
# PATCH-FIX-OPENSUSE libdevil-mng-pkgconfig.patch -- find libmng via pkg-config, the bundled FindMNG
# looks for mng.h, which libmng does not install
Patch7:         libdevil-mng-pkgconfig.patch
# PATCH-FIX-UPSTREAM libdevil-rotate-right-angles.patch https://github.com/DentonW/DevIL/issues/24 -- fix heap overflow in iluRotate(90/270) on non-square images
Patch8:         libdevil-rotate-right-angles.patch
# PATCH-FIX-UPSTREAM libdevil-save-tell-after-set-output.patch -- fix NULL call in ilSaveL() for TGA, TIFF and EXR
Patch9:         libdevil-save-tell-after-set-output.patch
BuildRequires:  OpenEXR-devel
BuildRequires:  cmake
BuildRequires:  file
BuildRequires:  gcc-c++
BuildRequires:  libjpeg-devel
BuildRequires:  libpng-devel
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libmng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(zlib)

%description
Developer's Image Library (DevIL) is a programmer's library to
develop applications with image loading capabilities. Control of
images is left to the developer, so unnecessary conversions, etc. are
not performed. DevIL can load, save, convert, manipulate, filter and
display a wide variety of image formats.

Currently, DevIL can load .bmp, .cut, .dds, .doom, .gif, .ico, .jpg,
.lbm, .mdl, .mng, .pal, .pbm, .pcd, .pcx, .pgm, .pic, .png, .ppm,
.psd, .psp, .raw, .sgi, .tga and .tif .hdr files.
Formats supported for saving include .bmp, .dds, .h, .jpg, .pal,
.pbm, .pcx, .hdr, .pgm,.png, .ppm, .raw, .sgi, .tga and .tif.

%package tools
Summary:        Tools that can be used when using DevIL libraries
License:        GPL-3.0-or-later AND LGPL-2.1-only
Requires:       libIL%{libIL} = %{version}

%description tools
Tools that can be used to work with DevIL libraries and convert various
formats.

%package -n libIL%{libIL}
Summary:        A cross-platform image library
License:        LGPL-2.1-only
Provides:       libdevil1 = %{version}
Obsoletes:      libdevil1 < %{version}

%description -n  libIL%{libIL}
Developer's Image Library (DevIL) is a programmer's library to
develop applications with image loading capabilities. Control of
images is left to the developer, so unnecessary conversions, etc. are
not performed. DevIL can load, save, convert, manipulate, filter and
display a wide variety of image formats.

Currently, DevIL can load .bmp, .cut, .dds, .doom, .gif, .ico, .jpg,
.lbm, .mdl, .mng, .pal, .pbm, .pcd, .pcx, .pgm, .pic, .png, .ppm,
.psd, .psp, .raw, .sgi, .tga and .tif .hdr files.
Formats supported for saving include .bmp, .dds, .h, .jpg, .pal,
.pbm, .pcx, .hdr, .pgm,.png, .ppm, .raw, .sgi, .tga and .tif.

%package -n DevIL-devel
Summary:        Header files for Developers Image Library
License:        LGPL-2.1-only
Requires:       libIL%{libIL} = %{version}
Provides:       libdevil-devel = %{version}
Obsoletes:      libdevil-devel < %{version}

%description -n DevIL-devel
Developer's Image Library (DevIL) is a programmer's library to develop
applications with image loading capabilities.

This package contains the development libraries and headers.

%prep
%setup -q -n DevIL
# Upstream ships CRLF line endings; normalize so patches apply cleanly
find . -type f | xargs file | grep 'text' | cut -d: -f1 | xargs perl -p -i -e 's/\r//g'
%autopatch -p1
# Upstream hardcodes lib/ as install libdir; fix for lib64
if [ "%{_lib}" != "lib" ]; then
  find DevIL -name CMakeLists.txt | xargs sed -i -e 's,DESTINATION lib,DESTINATION %{_lib},g'
  sed -i -e 's,exec_prefix}/lib$,exec_prefix}/%{_lib},' DevIL/src-IL/pkgconfig/*.pc.cmake.in DevIL/src-ILU/pkgconfig/*.pc.cmake.in DevIL/src-ILUT/pkgconfig/*.pc.cmake.in
fi
# FIXME: DevIL/src-IL/src/il_wdp.cpp unclear license: https://jxrlib.codeplex.com can stand as replacement
# make sure we don't compile this accidentally
> DevIL/src-IL/src/il_wdp.cpp

%build
cd DevIL
# - JP2 stays disabled (no jasper dependency, bsc#1144245)
# - LCMS stays disabled as in 1.7.8
# - NVTT DXTC backend not available in Factory
%cmake -DVERSION=%{version} -DIL_NO_JP2=1 -DIL_NO_LCMS=1 -DIL_USE_DXTC_NVIDIA=OFF
%cmake_build

%install
cd DevIL
%cmake_install

%ldconfig_scriptlets -n libIL%{libIL}

%files -n libIL%{libIL}
%{_libdir}/lib*.so.*
%license DevIL/COPYING
%doc DevIL/AUTHORS DevIL/CREDITS DevIL/NEWS DevIL/README.md DevIL/TODO

%files -n DevIL-devel
%{_libdir}/lib*.so
%{_includedir}/IL
%{_libdir}/pkgconfig/IL*.pc

%files tools
%{_bindir}/ilur

%changelog
