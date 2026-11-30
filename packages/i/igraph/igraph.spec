#
# spec file for package igraph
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


Name:           igraph
Version:        1.0.1
Release:        0
Summary:        A library for creating and manipulating graphs
License:        GPL-2.0-or-later
URL:            https://igraph.org/c/
Source0:        https://github.com/igraph/igraph/releases/download/%{version}/%{name}-%{version}.tar.gz
BuildRequires:  arpack-ng-devel
BuildRequires:  binutils
BuildRequires:  blas-devel
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  glpk-devel
BuildRequires:  gmp-devel
BuildRequires:  lapack-devel
BuildRequires:  libxml2-devel

%description
igraph is a library for creating and manipulating (un)directed graphs. It includes
implementations for classic graph theory problems like minimum spanning trees and
network flow, and also implements recent algorithms for network analysis, like
community structure search.

%package -n libigraph-devel
Summary:        Development files for %{name}
Requires:       libigraph4 = %{version}
Provides:       %{name}-devel = %{version}

%description -n libigraph-devel
Development files and header files for the igraph library.

%package -n libigraph4
Summary:        Library files for %{name}

%description -n libigraph4
Shared library for the igraph library.

%prep
%autosetup -p1

%build
%cmake -DBUILD_SHARED_LIBS=ON
%cmake_build

%check
%make_build -C build build_tests
%ctest

%install
%cmake_install
%fdupes %{buildroot}%{_prefix}

%ldconfig_scriptlets -n libigraph4

%files -n libigraph4
%license COPYING
%{_libdir}/libigraph.so.4*

%files -n libigraph-devel
%license COPYING
%doc AUTHORS CHANGELOG.md ChangeLog NEWS ONEWS
%{_includedir}/igraph
%{_libdir}/libigraph.so
%{_libdir}/pkgconfig/igraph.pc
%{_libdir}/cmake/igraph

%changelog
