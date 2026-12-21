#
# spec file for package ktoblzcheck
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


Name:           ktoblzcheck
%define libsoname lib%{name}1
Summary:        A library to check account numbers and bank codes of German banks
License:        LGPL-2.1-only
Group:          Productivity/Office/Finance
Version:        1.59
Release:        0
Source:         http://downloads.sourceforge.net/project/%{name}/%{name}-%{version}.tar.gz
Source1:        ktoblzcheck-tests-run
URL:            http://ktoblzcheck.sourceforge.net
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  libcurl-devel
BuildRequires:  pkg-config
BuildRequires:  python3
BuildRequires:  python3-devel
BuildRequires:  python3-openpyxl
BuildRequires:  sqlite3-devel

%description
KtoBLZCheck is a library to check account numbers and bank codes
of German banks. Both a library for other programs as well as a
short command-line tool is available. It is possible to check
pairs of account numbers and bank codes (BLZ) of German banks,
and to map bank codes (BLZ) to the clear-text name and location
of the bank.

%package devel
Summary:        KtoBLZCheck development files
Group:          Development/Libraries/C and C++
Requires:       %{libsoname} = %{version}
Provides:       %{libsoname}-devel = %{version}
Obsoletes:      %{libsoname}-devel < %{version}

%description devel
Libraries, includes etc to develop with ktoblzcheck library.

%package -n %{libsoname}
Summary:        Shared Libraries for ktoblzcheck
Group:          System/Libraries

%description -n %{libsoname}
This package contains shared Libraries for ktoblzcheck.

%package -n python3-%{name}
Summary:        KtoBLZCheck python-bindings
Group:          Development/Libraries/Python
Requires:       %{libsoname} = %{version}
Requires:       %{name} = %{version}
Provides:       python-ktoblzcheck = %{version}
Obsoletes:      python-%{name} < %{version}

%description -n python3-%{name}
This package contains the python-bindings for ktoblzcheck.

%package tests
Summary:        Upstream testsuite for ktoblzcheck
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       ktoblzcheck-data
Requires:       python3-%{name} = %{version}-%{release}

%description tests
Upstream functional tests for ktoblzcheck. They exercise the installed
ktoblzcheck and ibanchk command line tools and the Python bindings
against the ktoblzcheck-data bank data. Run
%{_libexecdir}/ktoblzcheck-tests/run to execute them.

%prep
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

install -Dpm0755 %{SOURCE1} %{buildroot}%{_libexecdir}/ktoblzcheck-tests/run
install -Dpm0755 src/python/test_ktoblzcheck.py %{buildroot}%{_libexecdir}/ktoblzcheck-tests/test_ktoblzcheck.py
run=%{buildroot}%{_libexecdir}/ktoblzcheck-tests/run
grep -q '@BINDIR@' "$run" && grep -q '@DATADIR@' "$run" || { echo "@BINDIR@/@DATADIR@ not in $run" >&2; exit 1; }
sed -i -e 's|@BINDIR@|%{_bindir}|g' -e 's|@DATADIR@|%{_datadir}/ktoblzcheck|g' "$run"
py=%{buildroot}%{_libexecdir}/ktoblzcheck-tests/test_ktoblzcheck.py
grep -q '^#!.*python' "$py" || { echo "python shebang not in $py" >&2; exit 1; }
sed -i '1s|^#!.*|#!/usr/bin/python3|' "$py"

%fdupes -s %{buildroot}

%post -n %{libsoname} -p /sbin/ldconfig

%postun -n %{libsoname} -p /sbin/ldconfig

%files
%doc AUTHORS ChangeLog NEWS README.md
%license COPYING
%{_bindir}/%{name}
%{_bindir}/ktoblzupdate
%{_bindir}/ibanchk
%{_mandir}/man1/%{name}.1*
%{_mandir}/man1/ibanchk.1*

%files -n %{libsoname}
%{_libdir}/*.so.*

%files devel
%doc AUTHORS ChangeLog NEWS README.md
%license COPYING
%{_libdir}/*.so
%{_libdir}/pkgconfig/%{name}.pc
%{_includedir}/%{name}.h
%{_includedir}/%{name}_export.h
%{_includedir}/iban.h
%{_libdir}/cmake/KtoBlzCheck

%files -n python3-%{name}
%{_libdir}/python*/site-packages
%{python3_sitearch}/*

%files tests
%{_libexecdir}/ktoblzcheck-tests/

%changelog
