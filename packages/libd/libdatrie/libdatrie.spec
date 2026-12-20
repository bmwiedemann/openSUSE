#
# spec file for package libdatrie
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


Name:           libdatrie
Version:        0.2.14
Release:        0
Summary:        Double-Array Trie Library
License:        LGPL-2.1-only
Group:          Development/Libraries/C and C++
URL:            https://linux.thai.net/~thep/datrie/datrie.html
Source:         https://linux.thai.net/pub/thailinux/software/libthai/%{name}-%{version}.tar.xz
Source1:        libdatrie-tests.run
Source99:       baselibs.conf
BuildRequires:  autoconf-archive
BuildRequires:  doxygen
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  xz

%description
This is an implementation of double-array structure for representing
trie, as proposed by Junichi Aoe.

%package -n libdatrie1
Summary:        Double-Array Trie Library
Group:          System/Libraries

%description -n libdatrie1
This is an implementation of double-array structure for representing
trie, as proposed by Junichi Aoe.

%package devel
Summary:        Development files for the Double-Array Trie library
Group:          Development/Libraries/C and C++
Requires:       libdatrie1 = %{version}

%description devel
This is an implementation of double-array structure for representing
trie, as proposed by Junichi Aoe.

This package contains the development files for libdatrie.

%package tests
Summary:        Upstream testsuite for libdatrie
Requires:       coreutils

%description tests
The upstream test suite for libdatrie, built from the same sources as
the library. It exercises the public trie API against the installed
library.

Run %{_libexecdir}/libdatrie-tests/run to execute the tests.

%prep
%autosetup -p1

%build
autoreconf -fiv
%configure \
        --disable-static \
        --with-html-docdir=%{_docdir}/libdatrie/html
%make_build
# Build the automake check programs for the -tests subpackage without
# running them. Build them without debug info so they add nothing to
# libdatrie-debugsource and no libdatrie-tests-debuginfo.
%make_build -C tests check TESTS= CFLAGS="%{optflags} -g0"

%install
%make_install
rm -f %{buildroot}%{_libdir}/libdatrie.la
# The tests are the TESTS/check_PROGRAMS list from tests/Makefile.am.
tests="test_walk test_iterator test_store-retrieve test_file test_serialization test_nonalpha test_null_trie test_term_state test_byte_alpha test_byte_list"
for t in $tests; do
    test -x "tests/.libs/$t" || { echo "missing test binary tests/.libs/$t" >&2; exit 1; }
done
found=$(find tests/.libs -maxdepth 1 -type f -name 'test_*' | wc -l)
test "$found" -eq 10 || { echo "expected 10 test binaries, found $found" >&2; exit 1; }
install -d %{buildroot}%{_libexecdir}/libdatrie-tests/bin
for t in $tests; do
    install -m 0755 "tests/.libs/$t" %{buildroot}%{_libexecdir}/libdatrie-tests/bin/
    strip --strip-unneeded %{buildroot}%{_libexecdir}/libdatrie-tests/bin/$t
    echo "$t"
done > %{buildroot}%{_libexecdir}/libdatrie-tests/tests.list
install -Dpm 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/libdatrie-tests/run
run=%{buildroot}%{_libexecdir}/libdatrie-tests/run
grep -q '@LIBDIR@' "$run" || { echo "@LIBDIR@ not in $run" >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|g' "$run"

%check
LD_LIBRARY_PATH=../datrie/.libs %make_build check

%ldconfig_scriptlets -n libdatrie1

%files -n libdatrie1
%license COPYING
%doc AUTHORS ChangeLog README
%{_libdir}/libdatrie.so.1*

%files devel
%doc README.migration
%doc %{_docdir}/libdatrie
%{_bindir}/trietool*
%{_mandir}/man*/trietool*.1%{?ext_man}
%{_includedir}/datrie/
%{_libdir}/libdatrie.so
%{_libdir}/pkgconfig/datrie-0.2.pc

%files tests
%{_libexecdir}/libdatrie-tests

%changelog
