#
# spec file for package shared_meataxe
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


%define lname   libmtx0
Name:           shared_meataxe
Version:        1.0.3
Release:        0
Summary:        Programs for working with matrix representations over finite fields
License:        GPL-2.0-or-later
Group:          Productivity/Scientific/Math
URL:            https://users.fmi.uni-jena.de/~king/SharedMeatAxe/
Source0:        https://github.com/simon-king-jena/SharedMeatAxe/releases/download/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:  pkgconfig
BuildRequires:  make
BuildRequires:  gcc
BuildRequires:  binutils
Requires:       %{lname} = %{version}
Conflicts:      tuc

%description
The SharedMeatAxe is a shared library version of the C MeatAxe,
together with a set of programs for working with matrix
representations over finite fields.

%package -n %{lname}
Summary:        Shared library for working with matrix representations over finite fields
Group:          System/Libraries
Recommends:     %{name} >= %{version}

%description -n %{lname}
The SharedMeatAxe is a shared library version of the C MeatAxe.
This package contains the libmtx shared library.

%package devel
Summary:        Development files for SharedMeatAxe
Group:          Development/Libraries/C and C++
Requires:       %{lname} = %{version}
Provides:       libmtx-devel = %{version}

%description devel
This package contains header files and libraries for developing
applications that use the SharedMeatAxe library.

%prep
%autosetup -p1

%build
%configure \
  --disable-static \
  --enable-tables
sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|g' libtool
sed -i 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|g' libtool
%make_build

%check
%make_build check

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print
strip %{buildroot}/%{_bindir}/*
strip %{buildroot}/%{_libdir}/lib*

%ldconfig_scriptlets -n %{lname}

%files
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/{cfcomp,chop,decomp,genmod,mkcycl,mkdotl,mkgraph,mkhom,mkhom_old,mkinc,mksub,mktree,orbrep,precond,pseudochop,pwkond,rad,soc,symnew,tcond,tuc,zad,zbl,zcf,zcl,zcp,zct,zcv,zef,zev,zfr,ziv,zkd,zmo,zmu,zmw,znu,zor,zpo,zpr,zpt,zqt,zro,zsc,zsi,zsp,zsy,ztc,zte,ztr,zts,zuk,zvp}
%{_datadir}/meataxe

%files -n %{lname}
%license COPYING
%{_libdir}/libmtx.so.0*

%files devel
%{_includedir}/meataxe.h
%{_libdir}/libmtx.so
%{_libdir}/pkgconfig/libmtx.pc

%changelog
