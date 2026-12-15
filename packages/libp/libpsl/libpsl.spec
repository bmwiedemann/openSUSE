#
# spec file for package libpsl
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2024 Andreas Stieger <Andreas.Stieger@gmx.de>
# Copyright (c) 2015 rpm@cicku.me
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


%define somajor 5
Name:           libpsl
Version:        0.23.3
Release:        0
Summary:        C library for the Publix Suffix List
License:        BSD-3-Clause AND MIT AND MPL-2.0
URL:            https://rockdaboot.github.io/libpsl
Source:         https://github.com/rockdaboot/libpsl/releases/download/%{version}/%{name}-%{version}.tar.gz
Source2:        https://github.com/rockdaboot/libpsl/releases/download/%{version}/%{name}-%{version}.tar.gz.sig
# https://savannah.nongnu.org/users/rockdaboot
# https://savannah.nongnu.org/people/viewgpg.php?user_id=87218
Source3:        %{name}.keyring
Source4:        libpsl-tests-run
Source5:        libpsl-tests-NOTICE
Source6:        MPL-2.0.txt
Source7:        CC0-1.0.txt
Source1000:     baselibs.conf
BuildRequires:  libunistring-devel
BuildRequires:  pkgconfig >= 0.9.0
BuildRequires:  publicsuffix
BuildRequires:  python3-base
BuildRequires:  pkgconfig(libidn2) >= 0.14

%description
libpsl is a C library to handle the Public Suffix List. A "public suffix" is a
domain name under which Internet users can directly register own names.

HTTP user agents can use it to avoid privacy-leaking "supercookies" and "super
domain" certificates. It is also use do highlight domain parts in a user interface
and sorting domain lists by site.

%package -n %{name}%{somajor}
Summary:        C library for the Publix Suffix List
# The libary code is MIT, with built-in data from publicsuffix
License:        MIT AND MPL-2.0
Recommends:     publicsuffix

%description -n %{name}%{somajor}
libpsl is a C library to handle the Public Suffix List. A "public suffix" is a
domain name under which Internet users can directly register own names.

HTTP user agents can use it to avoid privacy-leaking "supercookies" and "super
domain" certificates. It is also use do highlight domain parts in a user interface
and sorting domain lists by site.

%package        devel
Summary:        Development files for %{name}
License:        MIT
Requires:       %{name}%{somajor} = %{version}

%description    devel
libpsl is a C library to handle the Public Suffix List. A "public suffix" is a
domain name under which Internet users can directly register own names.

HTTP user agents can use it to avoid privacy-leaking "supercookies" and "super
domain" certificates. It is also use do highlight domain parts in a user interface
and sorting domain lists by site.

This package contains libraries and header files.
Developer documentation is in %{_docdir}/libpsl-devel/html .

%package -n     psl
Summary:        Commandline utility to explore the Public Suffix List
License:        MIT

%description -n psl
This package contains a commandline utility to explore the Public Suffix List,
for example it checks if domains are public suffixes, checks if cookie-domain
is acceptable for domains and so on.

HTTP user agents can use it to avoid privacy-leaking "supercookies" and "super
domain" certificates. It is also use do highlight domain parts in a user interface
and sorting domain lists by site.

%package tests
Summary:        Upstream testsuite for %{name}
License:        CC0-1.0 AND MIT AND MPL-2.0
Requires:       %{name}%{somajor} = %{version}-%{release}
Requires:       coreutils
Requires:       publicsuffix

%description tests
Upstream functional tests for libpsl. They check the installed library and
the Public Suffix List data it loads. Run %{_libexecdir}/libpsl-tests/run to
execute the tests and print a pass/fail/skip summary.

%prep
%autosetup -p1
# fix env shebang to call py3 directly
sed -i -e "1s|#!.*|#!%{_bindir}/python3|" src/psl-make-dafsa
# The tarball ships pre-generated PSL artifacts (the built-in
# src/suffixes_dafsa.h and the test tests/*.dafsa). Their snapshot can be
# newer than the packaged publicsuffix, and since their mtime beats the
# system list make never regenerates them - they then drift from the list
# test-is-public-all loads and the test fails. Drop them so all are
# regenerated from the system publicsuffix at build time.
rm -f src/suffixes_dafsa.h tests/psl.dafsa tests/psl_ascii.dafsa
# License and notice texts for the files shipped in the tests subpackage.
cp %{SOURCE5} %{SOURCE6} %{SOURCE7} .

%build
# default is libicu, but this just too heavy dependency. This library is part of the
# minimal system as curl uses it - but libidn2 is already used by curl directly, while
# icu is not
%configure \
	--disable-silent-rules \
	--disable-static \
	--with-psl-file=%{_datadir}/publicsuffix/public_suffix_list.dat \
	--with-psl-distfile=%{_datadir}/publicsuffix/public_suffix_list.dafsa
%make_build
# Build the check_PROGRAMS for packaging without running them (TESTS=). The
# real ELF is installed from .libs; readelf on the shipped binaries shows no
# build-tree RPATH or RUNPATH.
%make_build -C tests check TESTS= AM_LDFLAGS=

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print
# in psl-make-dafsa package to break build cycle
rm %{buildroot}%{_mandir}/man1/psl-make-dafsa.1
rm %{buildroot}%{_bindir}/psl-make-dafsa
# Install the prebuilt upstream test programs, their PSL test data and the
# runner. The real ELF is taken from .libs, not the libtool wrapper.
install -d %{buildroot}%{_libexecdir}/libpsl-tests/bin
install -d %{buildroot}%{_libexecdir}/libpsl-tests/data/tests
install -d %{buildroot}%{_libexecdir}/libpsl-tests/data/list/tests
for t in test-is-public test-is-public-all test-is-cookie-domain-acceptable test-is-public-builtin test-registrable-domain; do
	[ -x tests/.libs/$t ] || { echo "missing test program tests/.libs/$t" >&2; exit 1; }
	install -m 0755 tests/.libs/$t %{buildroot}%{_libexecdir}/libpsl-tests/bin/$t
done
install -m 0644 tests/psl.dafsa tests/psl_ascii.dafsa %{buildroot}%{_libexecdir}/libpsl-tests/data/tests
install -m 0644 list/tests/tests.txt %{buildroot}%{_libexecdir}/libpsl-tests/data/list/tests
install -m 0755 %{SOURCE4} %{buildroot}%{_libexecdir}/libpsl-tests/run
pslfile=%{_datadir}/publicsuffix/public_suffix_list.dat
pslsha=$(sha256sum "$pslfile" | cut -d ' ' -f1)
[ -n "$pslsha" ] || { echo "cannot hash $pslfile" >&2; exit 1; }
run=%{buildroot}%{_libexecdir}/libpsl-tests/run
sed -i -e "s|@LIBDIR@|%{_libdir}|" -e "s|@PSLFILE@|$pslfile|" -e "s|@PSL_SHA256@|$pslsha|" "$run"
if grep -Eq '@LIBDIR@|@PSLFILE@|@PSL_SHA256@' "$run"; then
	echo "unsubstituted placeholder in libpsl-tests/run" >&2
	exit 1
fi

%check
%make_build check

%ldconfig_scriptlets -n %{name}%{somajor}

%files -n %{name}%{somajor}
%license COPYING
%{_libdir}/libpsl.so.%{somajor}*

%files devel
%license COPYING
%doc AUTHORS NEWS
%doc docs/libpsl/html
%{_includedir}/libpsl.h
%{_libdir}/libpsl.so
%{_libdir}/pkgconfig/libpsl.pc

%files -n psl
%license COPYING
%doc AUTHORS NEWS
%{_bindir}/psl
%{_mandir}/man1/psl.1%{?ext_man}

%files tests
%license COPYING
%license MPL-2.0.txt
%license CC0-1.0.txt
%doc libpsl-tests-NOTICE
%dir %{_libexecdir}/libpsl-tests
%dir %{_libexecdir}/libpsl-tests/bin
%dir %{_libexecdir}/libpsl-tests/data
%dir %{_libexecdir}/libpsl-tests/data/tests
%dir %{_libexecdir}/libpsl-tests/data/list
%dir %{_libexecdir}/libpsl-tests/data/list/tests
%{_libexecdir}/libpsl-tests/run
%{_libexecdir}/libpsl-tests/bin/*
%{_libexecdir}/libpsl-tests/data/tests/*
%{_libexecdir}/libpsl-tests/data/list/tests/tests.txt

%changelog
