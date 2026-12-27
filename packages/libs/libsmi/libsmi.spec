#
# spec file for package libsmi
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


Name:           libsmi
Version:        0.6.0
Release:        0
Summary:        A Library to Access SMI MIB Information
License:        BSD-3-Clause AND TCL
Group:          System/Libraries
URL:            https://gitlab.ibr.cs.tu-bs.de/nm/libsmi
Source:         https://gitlab.ibr.cs.tu-bs.de/nm/libsmi/-/releases/v%{version}/downloads/libsmi-%{version}.tar.gz
Source1:        libsmi-tests-run
Source2:        libsmi.rpmlintrc
Patch0:         libsmi-x87-float-store.patch
BuildRequires:  cmake >= 3.16
BuildRequires:  diffutils
BuildRequires:  gawk
BuildRequires:  gcc
BuildRequires:  libxml2-tools
BuildRequires:  make
BuildRequires:  pkgconfig
Requires:       libsmi2 = %{version}
Requires:       wget

%description
Libsmi is a C library to access MIB module information through
a well defined API that hides the nasty details of locating
and parsing SMIv1/v2 MIB modules, SPPI PIB modules and YANG modules.

This package contains tools to check, dump, and convert MIB
definitions and a steadily maintained and revised archive
of all IETF and IANA maintained standard MIB, PIB and YANG modules.

%package -n libsmi2
Summary:        Libsmi Shared Libraries
Group:          System/Libraries
Requires:       %{name} = %{version}

%description -n libsmi2
Libsmi is a C library to access MIB module information through
a well defined API that hides the nasty details of locating
and parsing SMIv1/v2 MIB modules, SPPI PIB modules and YANG modules.

This package contains the shared library.

%package devel
Summary:        Development environment for libsmi library
Group:          Development/Libraries/C and C++
Requires:       glibc-devel
Requires:       libsmi2 = %{version}
Requires:       pkgconfig

%description devel
Libsmi is a C library to access MIB module information through
a well defined API that hides the nasty details of locating
and parsing SMIv1/v2 MIB modules.

This package contains development files needed to develop
libsmi-based applications.

%package tests
Summary:        Upstream test suite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       libxml2-tools
Requires:       sed
BuildArch:      noarch

%description tests
The upstream shell test suite for libsmi. It runs the installed tools
(smidump, smilint, smidiff, smistrip) against the installed MIB, PIB
and YANG modules.

Run %{_libexecdir}/libsmi-tests/run to execute the tests.

%prep
%autosetup -p1 -n libsmi-%{version}
# The IETF MIB license is shipped as a separate file
cp -p LICENSES/LicenseRef-IETF-Trust.txt IETF-MIB-LICENSE.txt

%build
%cmake -DLIBSMI_ENABLE_SMI=ON \
       -DLIBSMI_ENABLE_YANG=ON \
       -DLIBSMI_ENABLE_SMING=ON \
       -DLIBSMI_MIBDIR=%{_datadir}/mibs \
       -DLIBSMI_PIBDIR=%{_datadir}/pibs \
       -DLIBSMI_YANGDIR=%{_datadir}/libsmi-yang
%cmake_build

%install
%cmake_install
# CMake also installs LICENSE into the doc directory; it is shipped via %%license
rm -f %{buildroot}%{_docdir}/%{name}/LICENSE
# Install the upstream shell test suite and its expected outputs
install -d %{buildroot}%{_libexecdir}/libsmi-tests
cp -a test %{buildroot}%{_libexecdir}/libsmi-tests/
rm -f %{buildroot}%{_libexecdir}/libsmi-tests/test/Makefile.am \
      %{buildroot}%{_libexecdir}/libsmi-tests/test/Makefile.in \
      %{buildroot}%{_libexecdir}/libsmi-tests/test/files.am \
      %{buildroot}%{_libexecdir}/libsmi-tests/test/api-test.c \
      %{buildroot}%{_libexecdir}/libsmi-tests/test/smidump-sming.test
# SMIng is deprecated upstream and its test is not in the suite
rm -rf %{buildroot}%{_libexecdir}/libsmi-tests/test/dumps/sming
sed -e 's|@BINDIR@|%{_bindir}|g' \
    -e 's|@MIBDIR@|%{_datadir}/mibs|g' \
    -e 's|@PIBDIR@|%{_datadir}/pibs|g' \
    -e 's|@YANGDIR@|%{_datadir}/libsmi-yang|g' \
    %{SOURCE1} > %{buildroot}%{_libexecdir}/libsmi-tests/run
chmod 0755 %{buildroot}%{_libexecdir}/libsmi-tests/run
if grep -q '@[A-Z]*@' %{buildroot}%{_libexecdir}/libsmi-tests/run; then
    echo "unsubstituted placeholder in libsmi-tests/run" >&2
    exit 1
fi
test -f %{buildroot}%{_libexecdir}/libsmi-tests/test/common.sh
test -d %{buildroot}%{_libexecdir}/libsmi-tests/test/dumps

%check
%ctest

%post -n libsmi2 -p /sbin/ldconfig
%postun -n libsmi2 -p /sbin/ldconfig

%files
%license LICENSE IETF-MIB-LICENSE.txt
%doc ANNOUNCE NEWS README.md THANKS TODO
%doc doc/historic/draft-irtf-nmrg-sming-02.txt smi.conf-example
%{_bindir}/*
%{_datadir}/mibs/
%{_datadir}/pibs/
%{_datadir}/libsmi-yang/
%{_mandir}/man1/*.1*

%files -n libsmi2
%{_libdir}/libsmi.so.*

%files devel
%{_includedir}/*
%{_libdir}/libsmi.so
%{_libdir}/pkgconfig/libsmi.pc
%{_datadir}/aclocal/libsmi.m4
%{_libdir}/cmake/libsmi/
%{_mandir}/man3/*.3*

%files tests
%{_libexecdir}/libsmi-tests/

%changelog
