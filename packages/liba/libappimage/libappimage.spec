#
# spec file for package libappimage
#
# Copyright (c) 2026 SUSE LLC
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


%define libname libappimage-1_0
Name:           libappimage
Version:        1.0.4
Release:        0
Summary:        Implements functionality for dealing with AppImage files
License:        MIT
URL:            https://github.com/AppImageCommunity/%{name}
Source0:        https://github.com/AppImage/%{name}/archive/v%{version}-5.tar.gz#/%{name}-%{version}-5.tar.gz
Patch0:         libappimage-hashlib-includes.patch
%global _lto_cflags %{nil}
BuildRequires:  cmake
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  gcc-c++
BuildRequires:  boost-devel
BuildRequires:  desktop-file-utils
BuildRequires:  glib2-devel
BuildRequires:  cairo-devel
BuildRequires:  librsvg-devel
BuildRequires:  fuse-devel
BuildRequires:  squashfuse-devel
BuildRequires:  xdg-utils-cxx-devel
BuildRequires:  libarchive-devel
BuildRequires:  libboost_filesystem-devel
BuildRequires:  xz-devel

%description
This library is part of the AppImage project. It implements functionality for dealing with AppImage files. It is written in C++ and is using Boost.

%package -n %{libname}
Summary:        Implements functionality for dealing with AppImage files
Provides:       libappimage = %{version}

%description -n %{libname}
This library is part of the AppImage project. It implements functionality for
dealing with AppImage files.

%package        devel
Summary:        Development files for %{name}
Requires:       %{libname} = %{version}

%description    devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%prep
%setup -q -n %{name}-%{version}-5
%patch -P 0 -p1

%build
%cmake -DBUILD_TESTING=OFF -DUSE_SYSTEM_BOOST=ON -DUSE_SYSTEM_LIBARCHIVE=ON -DUSE_SYSTEM_SQUASHFUSE=ON -DUSE_SYSTEM_XDGUTILS=ON -DUSE_SYSTEM_XZ=ON
%cmake_build

%install
%cmake_install

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files -n %{libname}
%license LICENSE
%{_libdir}/*.so.*

%files devel
%license LICENSE
%{_includedir}/appimage
%{_libdir}/*.so
%{_libdir}/*.a
%{_libdir}/cmake/libappimage/
%{_libdir}/pkgconfig/libappimage.pc

%changelog
