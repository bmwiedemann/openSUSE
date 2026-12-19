#
# spec file for package liboauth
#
# Copyright (c) 2015 SUSE LINUX Products GmbH, Nuernberg, Germany.
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via http://bugs.opensuse.org/
#


Name:           liboauth
Version:        1.0.3
Release:        1
License:        MIT
Summary:        OAuth library
# also see https://github.com/x42/liboauth
Url:            https://sourceforge.net/projects/liboauth/
Group:          Development/Libraries/C and C++
BuildRequires:  pkg-config
BuildRequires:  libcurl-devel
BuildRequires:  libopenssl-devel
BuildRequires:  libtool
BuildRoot:      %{_tmppath}/%{name}-%{version}-build
Source0:        https://sourceforge.net/projects/liboauth/files/liboauth-%{version}.tar.gz
Source1:        baselibs.conf
Source2:        liboauth-tests-run
Patch0:         liboauth-openssl_1.1_compatibility.patch

%description
liboauth is a collection of c functions implementing the http://oauth.net API.

liboauth provides functions to escape and encode stings according to
OAuth specifications and offers high-level functionality built on top to sign
requests or verify signatures using either NSS or OpenSSL for calculating
the hash/signatures.

%define libname liboauth0
%package -n %{libname}
Group:          System/Libraries
Summary:        Shared library from liboauth
%description -n %{libname}
liboauth is a collection of c functions implementing the http://oauth.net API.

liboauth provides functions to escape and encode stings according to
OAuth specifications and offers high-level functionality built on top to sign
requests or verify signatures using either NSS or OpenSSL for calculating
the hash/signatures.

This archive contains the shared library files from liboauth.

%package devel
Summary:        Development and Include Files for liboauth
Group:          Development/Libraries/C and C++
Requires:       glibc-devel
Requires:       %{libname} = %{version}
%description devel
liboauth is a collection of c functions implementing the http://oauth.net API.

liboauth provides functions to escape and encode stings according to
OAuth specifications and offers high-level functionality built on top to sign
requests or verify signatures using either NSS or OpenSSL for calculating
the hash/signatures.

This archive contains the header files for liboauth development.

%if 0%{?suse_version} > 1500
%package tests
Summary:        Upstream test suite for liboauth
Requires:       coreutils
Requires:       locale(glibc:en_US.utf8)

%description tests
The upstream liboauth test programs tcwiki, tceran and tcother. They
check OAuth 1.0 URL and parameter encoding, request normalization and
HMAC-SHA1/RSA-SHA1 signing against fixed test vectors.

Run %{_libexecdir}/liboauth-tests/run to test the installed library.
%endif

%prep
%autosetup -p1

%build
sed -i -e '/^Libs.private/d' -e '/^Requires.private/d' oauth.pc.in
autoreconf --force --install
%configure --disable-static --with-pic
make %{?_smp_flags} all
%if 0%{?suse_version} > 1500
# build the test programs without running them
%make_build -C tests tcwiki tceran tcother
%endif

%install
make install DESTDIR=%{buildroot}
# empty dependency libs
rm -f %{buildroot}%{_libdir}/liboauth.la
%if 0%{?suse_version} > 1500
install -d %{buildroot}%{_libexecdir}/liboauth-tests/bin
install -m0755 tests/.libs/tcwiki tests/.libs/tceran tests/.libs/tcother \
    %{buildroot}%{_libexecdir}/liboauth-tests/bin/
install -m0755 %{SOURCE2} %{buildroot}%{_libexecdir}/liboauth-tests/run
grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/liboauth-tests/run || \
    { echo 'LIBDIR placeholder not found in the tests runner' >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|' %{buildroot}%{_libexecdir}/liboauth-tests/run
%endif

%if 0%{?suse_version} > 1500
%check
%make_build check
%endif

%post   -n %{libname} -p /sbin/ldconfig

%postun -n %{libname} -p /sbin/ldconfig

%files -n %{libname}
%defattr(-,root,root)
%doc AUTHORS COPYING* README
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_includedir}/*.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/oauth.pc
%{_mandir}/man*/*

%if 0%{?suse_version} > 1500
%files tests
%defattr(-,root,root)
%dir %{_libexecdir}/liboauth-tests
%dir %{_libexecdir}/liboauth-tests/bin
%{_libexecdir}/liboauth-tests/run
%{_libexecdir}/liboauth-tests/bin/tcwiki
%{_libexecdir}/liboauth-tests/bin/tceran
%{_libexecdir}/liboauth-tests/bin/tcother
%endif

%changelog
