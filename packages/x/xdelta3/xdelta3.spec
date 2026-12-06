#
# spec file for package xdelta3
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


Name:           xdelta3
Version:        3.2.2
Release:        0
Summary:        A diff utility which works with binary files
License:        Apache-2.0
URL:            https://github.com/jmacd/xdelta
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(liblzma)
# xdelta is being dropped
Provides:       xdelta = %{version}
Obsoletes:      xdelta < %{version}

%description
Xdelta3 is a set of tools designed to compute changes between
binary files.  These changes (delta files) are similar to the output of the
"diff" program, in that they may be used to store and transmit only the
changes between files.  The "delta files" that Xdelta3 manages are
stored in RFC3284 (VCDIFF) format.

%package -n libxdelta3-3
Summary:        VCDIFF (RFC 3284) delta compression library
Group:          System/Libraries

%description -n libxdelta3-3
Xdelta3 is a library and command-line tool for delta compression using
VCDIFF/RFC 3284 streams.

%package devel
Summary:        Development files for %{name}
Group:          Development/Libraries/C and C++
Requires:       libxdelta3-3 = %{version}

%description devel
This package contains development files and headers for %{name}.

%prep
%autosetup -p1

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DXD3_ARMOR=OFF
%cmake_build

%install
%cmake_install

# Create compat symlinks
ln -sv xdelta3 %{buildroot}%{_bindir}/xdelta
ln -sv xdelta3.1 %{buildroot}%{_mandir}/man1/xdelta.1

%check
%ctest

%ldconfig_scriptlets -n libxdelta3-3

%files
%license LICENSE
%doc NEWS README.md
%{_bindir}/xdelta
%{_bindir}/xdelta3
%{_mandir}/man1/xdelta.1%{?ext_man}
%{_mandir}/man1/xdelta3.1%{?ext_man}

%files -n libxdelta3-3
%license LICENSE
%{_libdir}/libxdelta3.so.*

%files devel
%{_includedir}/xdelta3.h
%{_libdir}/libxdelta3.so
%{_libdir}/pkgconfig/xdelta3.pc
%{_libdir}/cmake/xdelta3/

%changelog
