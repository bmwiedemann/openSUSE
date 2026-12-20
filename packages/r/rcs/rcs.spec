#
# spec file for package rcs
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


Name:           rcs
Version:        5.10.1
Release:        0
Summary:        Revision Control System
License:        GPL-3.0-or-later
Group:          Development/Tools/Version Control
URL:            https://www.gnu.org/software/rcs/
Source:         https://ftp.gnu.org/pub/gnu/rcs/%{name}-%{version}.tar.lz
Source1:        https://ftp.gnu.org/pub/gnu/rcs/%{name}-%{version}.tar.lz.sig
Source2:        rcs.keyring
Source3:        rcs-tests-run
Source4:        rcs-tests-rpmlintrc
Patch0:         reproducible-build.diff
Patch1:         rcs-configure-c99.patch
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  ed
BuildRequires:  groff
BuildRequires:  lzip
Requires:       diffutils

%description
RCS, the Revision Control System, manages multiple revisions of files.
RCS can store, retrieve, log, identify, and merge revisions. It is
useful for files that are frequently revised, for example: programs,
documentation, graphics, and papers.

%package tests
Summary:        Upstream testsuite for rcs
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       sed
Requires:       which

%description tests
Upstream functional testsuite for RCS. It runs the upstream test
scripts against the installed rcs commands. Run it with
/usr/libexec/rcs-tests/run.

%prep
%autosetup -p1

%build
autoreconf -f
ac_cv_path_SENDMAIL=%{_sbindir}/sendmail \
%configure
%make_build
# Build the btdt test helper now: the install step runs before check,
# and the install step ships it. Compile it without debug info so it
# needs no debuginfo subpackage.
%make_build -C tests btdt CFLAGS="%{optflags} -g0"

%check
%make_build check

%install
%make_install
mkdir -p %{buildroot}%{_defaultdocdir}/rcs

test -x tests/btdt || { echo "tests/btdt was not built" >&2 ; exit 1 ; }
expected=$(sed -n '/^TESTS[[:space:]]*=/,/^[[:space:]]*$/p' tests/Makefile.am | grep -oE 't[0-9]{3}')
actual=$(cd tests && ls t[0-9][0-9][0-9])
test "$expected" = "$actual" || { echo "test list changed: $expected vs $actual" >&2 ; exit 1 ; }
install -d %{buildroot}%{_libexecdir}/rcs-tests
install -m 0755 tests/btdt %{buildroot}%{_libexecdir}/rcs-tests/btdt
strip --strip-unneeded %{buildroot}%{_libexecdir}/rcs-tests/btdt
install -m 0644 tests/common tests/common-d tests/common-i tests/common-kn tests/common-v tests/compgate %{buildroot}%{_libexecdir}/rcs-tests/
install -m 0644 tests/t[0-9][0-9][0-9] %{buildroot}%{_libexecdir}/rcs-tests/
cp -a tests/fake %{buildroot}%{_libexecdir}/rcs-tests/fake
install -m 0755 %{SOURCE3} %{buildroot}%{_libexecdir}/rcs-tests/run
grep -q '@BINDIR@' %{buildroot}%{_libexecdir}/rcs-tests/run || { echo '@BINDIR@ missing' >&2 ; exit 1 ; }
sed -i 's|@BINDIR@|%{_bindir}|' %{buildroot}%{_libexecdir}/rcs-tests/run

%files
%{_defaultdocdir}/rcs
%{_bindir}/*
%license COPYING
%doc AUTHORS README NEWS THANKS ChangeLog
%{_mandir}/man?/*.gz
%{_infodir}/*.*

%files tests
%license COPYING
%dir %{_libexecdir}/rcs-tests
%{_libexecdir}/rcs-tests/btdt
%{_libexecdir}/rcs-tests/run
%{_libexecdir}/rcs-tests/common
%{_libexecdir}/rcs-tests/common-d
%{_libexecdir}/rcs-tests/common-i
%{_libexecdir}/rcs-tests/common-kn
%{_libexecdir}/rcs-tests/common-v
%{_libexecdir}/rcs-tests/compgate
%{_libexecdir}/rcs-tests/fake
%{_libexecdir}/rcs-tests/t[0-9][0-9][0-9]

%changelog
