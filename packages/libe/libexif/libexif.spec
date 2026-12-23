#
# spec file for package libexif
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


Name:           libexif
Version:        0.6.26
Release:        0
URL:            http://libexif.sourceforge.net
Summary:        An EXIF Tag Parsing Library for Digital Cameras
License:        LGPL-2.1-or-later
Group:          Development/Libraries/C and C++
BuildRoot:      %{_tmppath}/%{name}-%{version}-build
Source0:        https://github.com/libexif/libexif/releases/download/v%version/libexif-%version.tar.bz2
Source2:        https://github.com/libexif/libexif/releases/download/v%version/libexif-%version.tar.bz2.asc
Source3:        %name.keyring
Source1:        baselibs.conf
Source4:        libexif-tests-run
BuildRequires:  doxygen
BuildRequires:  pkg-config

%define pname libexif12

%define debug_package_requires %{pname} = %{version}-%{release}

%package -n %{pname}
Summary:        An EXIF Tag Parsing Library for Digital Cameras
Group:          System/Libraries
Provides:       libexif = %{version}
Obsoletes:      libexif < %{version}

%description
This library is used to parse EXIF information from JPEGs created by
digital cameras.

%description -n %{pname}
This library is used to parse EXIF information from JPEGs created by
digital cameras.

%package devel
Summary:        An EXIF Tag Parsing Library for Digital Cameras (Development files)
Group:          Development/Libraries/C and C++
Requires:       %{pname} = %{version}
Requires:       glibc-devel

%description devel
This library is used to parse EXIF information from JPEGs created by
digital cameras.

%package tests
Summary:        Upstream test suite for libexif
Group:          Development/Libraries/C and C++
Requires:       coreutils
Requires:       diffutils
Requires:       libexif12 = %{version}-%{release}
Requires:       sed

%description tests
This package contains the upstream test suite for libexif, including the
test images it parses. Run %{_libexecdir}/libexif-tests/run to test the
installed library.

%prep
%setup -q

%build
export CFLAGS="%optflags $(getconf LFS_CFLAGS)"
%configure \
	--disable-static \
	--with-doc-dir=%{_docdir}/%{name}
%make_build
# Build the check programs for the -tests subpackage without running them.
%make_build -C test check-am TESTS=

%check
make check

%install
%makeinstall
%find_lang %{name}-12
rm -f %{buildroot}/%{_libdir}/*.la

mkdir -p %{buildroot}%{_libexecdir}/libexif-tests/testdata
for t in test-mem test-mnote test-value test-integers test-parse \
	test-parse-from-data test-tagtable test-sorted test-fuzzer \
	test-extract test-null test-gps; do
	install -m 0755 test/.libs/$t %{buildroot}%{_libexecdir}/libexif-tests/
done
install -m 0755 test/parse-regression.sh test/swap-byte-order.sh \
	test/extract-parse.sh test/check-mnote.sh test/check-failmalloc.sh \
	%{buildroot}%{_libexecdir}/libexif-tests/
install -m 0644 test/inc-comparetool.sh %{buildroot}%{_libexecdir}/libexif-tests/
install -m 0644 test/testdata/* %{buildroot}%{_libexecdir}/libexif-tests/testdata/
install -m 0755 %{SOURCE4} %{buildroot}%{_libexecdir}/libexif-tests/run
sed -i 's|@LIBDIR@|%{_libdir}|g' %{buildroot}%{_libexecdir}/libexif-tests/run

%post -n %{pname} -p /sbin/ldconfig

%postun -n %{pname} -p /sbin/ldconfig

%files -n %{pname} -f %{name}-12.lang
%defattr(-,root,root)
%{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%doc %{_docdir}/%{name}
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/*

%files tests
%defattr(-,root,root)
%{_libexecdir}/libexif-tests/

%changelog
