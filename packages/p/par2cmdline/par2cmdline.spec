#
# spec file for package par2cmdline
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


# Static libpar2.a/libpar2cli.a must carry real code and debuginfo;
# keep LTO through fat objects instead of slim ones.
%define _lto_cflags -flto=auto -ffat-lto-objects
Name:           par2cmdline
Version:        2.0.0
Release:        0
Summary:        A PAR 2.0 compatible file creation, verification, and repair tool
License:        GPL-2.0-or-later
URL:            https://github.com/Parchive/par2cmdline
Source:         https://github.com/Parchive/par2cmdline/releases/download/v%{version}/%{name}-%{version}.tar.gz
Source1:        par2cmdline-tests.run
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(cxxopts) >= 3
# The following 2 provides/obsoletes lines have been added becase at one point
# the 'par' package was updated to use the 'par2cmdline' sources. Any package
# that depends on 'par' version 0.8.0 should actually depend on 'par2cmdline'
# version 0.8.0.  The last/latest version of 'par' package should be 1.1 which
# makes this "relatively" safe to do.
Provides:       par = 0.8.0
Obsoletes:      par < 0.8.0
Provides:       par2 = %{version}

%description
par2cmdline is a program for creating and using PAR2 files to detect damage in
data files and repair them if necessary. It can be used with any kind of file.

%package devel
Summary:        Static library and headers for par2cmdline
Requires:       %{name} = %{version}

%description devel
Static libraries, public headers and CMake package files for developing
applications on top of par2cmdline's par2 library.

%package tests
Summary:        Upstream integration testsuite for par2cmdline
License:        GPL-2.0-or-later
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       /bin/sh
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       gzip
Requires:       sed
Requires:       tar
Requires:       which

%description tests
The upstream par2cmdline integration testsuite, run against the installed
par2 binary. Run /usr/libexec/par2cmdline-tests/run to test the installed
package. The runner prints a pass/fail/skip summary.

%prep
%autosetup -p1

%build
%cmake -DPAR2_SYSTEM_CXXOPTS:BOOL=ON
%cmake_build

%install
install -d %{buildroot}%{_libexecdir}/%{name}-tests
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/%{name}-tests/run
cp -a tests %{buildroot}%{_libexecdir}/%{name}-tests/
rm -rf %{buildroot}%{_libexecdir}/%{name}-tests/tests/testcollision \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/CMakeLists.txt \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/unit_test_runner \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/consumer.cpp \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/consumer_build \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/consumer_build.ps1 \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/testfuncs.ps1 \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/generate-block-count-wrap-fixture.py \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/generate-codepage-name-fixture.py \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/generate-hash-mismatch-fixture.py \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/generate-unicode-name-fixture.py \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests/testMem
rm -f %{buildroot}%{_libexecdir}/%{name}-tests/tests/*.ps1
runner=%{buildroot}%{_libexecdir}/%{name}-tests/run
grep -q '^PAR2_BIN="@BINDIR@/par2"$' "$runner" || { echo "PAR2_BIN placeholder not found in $runner" >&2; exit 1; }
sed -i 's|^PAR2_BIN="@BINDIR@/par2"$|PAR2_BIN="%{_bindir}/par2"|' "$runner"
%cmake_install

%check
%ctest

%files
%license COPYING
%doc AUTHORS ChangeLog README.md
%{_bindir}/par2
%{_bindir}/par2create
%{_bindir}/par2repair
%{_bindir}/par2verify
%{_mandir}/man1/par2.1%{?ext_man}
%{_mandir}/man1/par2create.1%{?ext_man}
%{_mandir}/man1/par2repair.1%{?ext_man}
%{_mandir}/man1/par2verify.1%{?ext_man}

%files devel
%{_includedir}/par2/
%{_libdir}/libpar2.a
%{_libdir}/libpar2cli.a
%{_libdir}/cmake/par2/

%files tests
%license COPYING
%{_libexecdir}/%{name}-tests/

%changelog
