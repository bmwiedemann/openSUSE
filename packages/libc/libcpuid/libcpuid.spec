#
# spec file for package libcpuid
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


%define so_ver  18
Name:           libcpuid
Version:        0.8.2
Release:        0
Summary:        Library providing x86 CPU identification
License:        BSD-2-Clause
URL:            https://github.com/anrieff/libcpuid
Source0:        https://github.com/anrieff/libcpuid/releases/download/v%{version}/libcpuid-%{version}.tar.gz
Source1:        libcpuid-tests-run.sh
Patch1:         1001-fix-soversion.patch
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  help2man
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  python3-base
ExclusiveArch:  %{arm64} %{arm32} %{ix86} %{x86_64} riscv64

%description
Libcpuid provides CPU identification for the x86 (and x86_64) architectures.

%package tools
Summary:        Tools based on %{name}

%description tools
This package provides tools based on %{name}.

%package devel
Summary:        Development files for %{name}
Requires:       %{name}%{so_ver} = %{version}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.
For details about the programming API, please see the docs
on the project's site (http://libcpuid.sourceforge.net/)

%package -n %{name}%{so_ver}
Summary:        Library providing CPU identification for x86

%description -n %{name}%{so_ver}
Libcpuid provides CPU identification for the x86 (and x86_64)
architectures.

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name}-tools = %{version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       python3-base
Requires:       sed
BuildArch:      noarch

%description tests
The upstream CPU-database test suite for %{name}. It feeds recorded
CPUID data to the installed cpuid_tool and compares the reported CPU
information.

Run it with:
  %{_libexecdir}/libcpuid-tests/run

%prep
%autosetup -p1

%build
autoreconf -f -i
%configure \
  --enable-static=no
%make_build

%install
%make_install

# Drop useless libtool files
find %{buildroot} -type f -name "*.la" -delete -print

# Generate manpages
help2man ./cpuid_tool/cpuid_tool > cpuid_tool.1
install -D -p -m 0644 cpuid_tool.1 \
  %{buildroot}%{_mandir}/man1/cpuid_tool.1

# Install the upstream CPU-database testsuite for the installed run.
install -D -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/libcpuid-tests/run
install -D -m 0755 tests/run_tests.py \
  %{buildroot}%{_libexecdir}/libcpuid-tests/run_tests.py
sed -i '1s|^#!%{_bindir}/env python3$|#!%{_bindir}/python3|' \
  %{buildroot}%{_libexecdir}/libcpuid-tests/run_tests.py
grep -q '^#!%{_bindir}/python3$' %{buildroot}%{_libexecdir}/libcpuid-tests/run_tests.py || {
  echo "run_tests.py: python shebang was not rewritten" >&2; exit 1; }
sed -i -e 's|@CPUID_TOOL@|%{_bindir}/cpuid_tool|' \
       -e 's|@TESTS_DATADIR@|%{_datadir}/libcpuid-tests|' \
  %{buildroot}%{_libexecdir}/libcpuid-tests/run
if grep -q '@CPUID_TOOL@\|@TESTS_DATADIR@' \
  %{buildroot}%{_libexecdir}/libcpuid-tests/run; then
  echo "libcpuid-tests/run: placeholders were not substituted" >&2; exit 1
fi
# Ship the whole test-data tree from the pristine tarball so the
# installed run covers all tests.
mkdir -p %{buildroot}%{_datadir}/libcpuid-tests
tar -xzf %{SOURCE0} --force-local \
  -C %{buildroot}%{_datadir}/libcpuid-tests --strip-components=2 \
  libcpuid-%{version}/tests/amd libcpuid-%{version}/tests/arm \
  libcpuid-%{version}/tests/hygon libcpuid-%{version}/tests/intel \
  libcpuid-%{version}/tests/via libcpuid-%{version}/tests/zhaoxin

%check
%make_build test

%ldconfig_scriptlets -n %{name}%{so_ver}

%files tools
%{_bindir}/cpuid_tool
%{_mandir}/man1/cpuid_tool.1%{?ext_man}

%files -n %{name}%{so_ver}
%license COPYING AUTHORS
%{_libdir}/%{name}.so.%{so_ver}*

%files devel
%{_includedir}/%{name}
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%files tests
%{_libexecdir}/libcpuid-tests/
%{_datadir}/libcpuid-tests/

%changelog
