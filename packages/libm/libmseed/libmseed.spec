#
# spec file for package libmseed
#
# Copyright (c) 2026 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%define sover 3
Name:           libmseed
Version:        3.6.0
Release:        0
Summary:        MiniSEED data format library
License:        Apache-2.0
URL:            https://earthscope.github.io/libmseed/
Source:         https://github.com/EarthScope/libmseed/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        libmseed-tests-run
Source2:        LICENSE.tau

%description
The miniSEED library provides a framework for manipulation of miniSEED records,
a format commonly used for seismological time series and related data. The
library includes the functionality to read and write data records, in addition
to reconstructing time series from multiple records.

%package -n %{name}%{sover}
Summary:        MiniSEED data format library

%description -n %{name}%{sover}
The miniSEED library provides a framework for manipulation of miniSEED records,
a format commonly used for seismological time series and related data. The
library includes the functionality to read and write data records, in addition
to reconstructing time series from multiple records.

This package contains the shared library.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{sover} = %{version}

%description devel
The miniSEED library provides a framework for manipulation of miniSEED records,
a format commonly used for seismological time series and related data. The
library includes the functionality to read and write data records, in addition
to reconstructing time series from multiple records.

This package contains files required for building using %{name}.

# The bundled Tau framework requires 64-bit pointers.
%ifnarch %{ix86}
%package tests
Summary:        Upstream testsuite for %{name}
License:        Apache-2.0 AND MIT
Requires:       coreutils
Requires:       gawk
Requires:       sed

%description tests
The upstream test suite for the miniSEED library. The tests exercise the
installed public library API with the reference data shipped by upstream.

Run the tests with:
  %{_libexecdir}/libmseed-tests/run
%endif

%prep
%autosetup -p1
cp %{SOURCE2} .

%build
%make_build
%ifnarch %{ix86}
%make_build shared
%make_build -C test test-runner
%endif

%install
%make_install \
	PREFIX=%{_prefix} \
	LIBDIR=%{_libdir} \
	DOCDIR=%{_docdir}/%{name} \
	install

%ifnarch %{ix86}
install -d %{buildroot}%{_libexecdir}/libmseed-tests/bin
install -m 0755 test/test-runner %{buildroot}%{_libexecdir}/libmseed-tests/bin/
cp -r test/data %{buildroot}%{_libexecdir}/libmseed-tests/data
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/libmseed-tests/run
grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/libmseed-tests/run || { echo "LIBDIR placeholder missing in runner" >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|g' %{buildroot}%{_libexecdir}/libmseed-tests/run
%endif

%ldconfig_scriptlets -n %{name}%{sover}

%files -n %{name}%{sover}
%license LICENSE
%doc ChangeLog README*
%{_libdir}/libmseed.so.%{sover}{,.*}

%files devel
%license LICENSE
%{_docdir}/libmseed
%{_includedir}/libmseed.h
%{_libdir}/libmseed.so
%{_libdir}/pkgconfig/mseed.pc

%ifnarch %{ix86}
%files tests
%license LICENSE.tau
%{_libexecdir}/libmseed-tests/
%endif

%changelog
