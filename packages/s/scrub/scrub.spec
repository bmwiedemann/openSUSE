#
# spec file for package scrub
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


Name:           scrub
Version:        2.6.1
Release:        0
Summary:        Disk scrubbing program
License:        GPL-2.0-only
Group:          Productivity/File utilities
URL:            https://code.google.com/p/diskscrub/
Source0:        https://github.com/chaos/scrub/releases/download/%{version}/%{name}-%{version}.tar.gz
Source1:        scrub-tests.run
Patch0:         scrub-fix-build.patch

%description
Scrub writes patterns on files or disk devices to make
retrieving the data more difficult.  It operates in one of three modes:
1) the special file corresponding to an entire disk is scrubbed
   and all data on it is destroyed.
2) a regular file is scrubbed and only the data in the file
   (and optionally its name in the directory entry) is destroyed.
3) a regular file is created, expanded until
   the file system is full, then scrubbed as in 2).

%package tests
Summary:        Upstream testsuite for %{name}
Group:          Productivity/File utilities
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       sed

%description tests
Upstream testsuite for %{name}. It exercises the installed scrub tool
against regular files using the different scrubbing patterns and checks
the recorded output.
Run %{_libexecdir}/%{name}-tests/run to execute it.

%prep
%autosetup -p1

%build
%configure --program-prefix=%{?_program_prefix:%{_program_prefix}}
make %{?_smp_mflags}
# Build the test helpers in a copy, so the main tree and its debug info
# stay unchanged. The check section runs the suite as before.
cp -a . ../scrub-tests-build
make %{?_smp_mflags} -C ../scrub-tests-build/test check TESTS=

%check
make check

%install
make install DESTDIR=$RPM_BUILD_ROOT

# Install the upstream tests and the helpers built above.
testsdir=$RPM_BUILD_ROOT%{_libexecdir}/%{name}-tests
testbuild=../scrub-tests-build/test
install -d "$testsdir/bin"
for helper in aestest pad pat tgetsize tsig tsize; do
    test -x "$testbuild/$helper" || { echo "missing test helper $testbuild/$helper" >&2; exit 1; }
    install -m 0755 "$testbuild/$helper" "$testsdir/bin/$helper"
    strip --strip-unneeded "$testsdir/bin/$helper"
done
for tn in t00 t01 t02 t03 t04 t05 t06 t07 t08 t09 t10 t11 t12 t13 \
          t14 t15 t16 t17 t18 t19 t20 t21 t22; do
    test -f "$testbuild/$tn" || { echo "missing test script $testbuild/$tn" >&2; exit 1; }
    install -m 0755 "$testbuild/$tn" "$testsdir/$tn"
    # t09 and t10 read host specific expected output, their empty .exp
    # files are unused.
    case "$tn" in
        t09|t10) ;;
        *) test -f "$testbuild/$tn.exp" || { echo "missing test data $testbuild/$tn.exp" >&2; exit 1; }
           install -m 0644 "$testbuild/$tn.exp" "$testsdir/$tn.exp" ;;
    esac
done
install -m 0755 %{SOURCE1} "$testsdir/run"
sed -i 's|@BINDIR@|%{_bindir}|' "$testsdir/run"

%files
%defattr(-,root,root)
%license COPYING
%doc ChangeLog NEWS DISCLAIMER README
%{_bindir}/scrub
%{_mandir}/man1/*

%files tests
%defattr(-,root,root)
%dir %{_libexecdir}/%{name}-tests
%dir %{_libexecdir}/%{name}-tests/bin
%{_libexecdir}/%{name}-tests/run
%{_libexecdir}/%{name}-tests/t[0-9][0-9]
%{_libexecdir}/%{name}-tests/t[0-9][0-9].exp
%{_libexecdir}/%{name}-tests/bin/*

%changelog
