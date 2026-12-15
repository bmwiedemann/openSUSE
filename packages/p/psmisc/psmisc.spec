#
# spec file for package psmisc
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


%bcond_without apparmor

Name:           psmisc
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  dejagnu
BuildRequires:  gcc-c++
BuildRequires:  gettext-devel
BuildRequires:  glibc-devel
BuildRequires:  libselinux-devel
BuildRequires:  linux-glibc-devel >= 4.12
BuildRequires:  ncurses-devel
BuildRequires:  netcat-openbsd
%if %{with apparmor}
BuildRequires:  pkgconfig(libapparmor)
%endif
URL:            https://gitlab.com/psmisc/psmisc/
Version:        23.7
Release:        0
Provides:       ps:/usr/bin/killall
Summary:        Utilities for managing processes on your system
License:        GPL-2.0-or-later
Group:          System/Monitoring
Source:         https://gitlab.com/%{name}/%{name}/-/archive/v%{version}/%{name}-v%{version}.tar.bz2
Source1:        %{name}-tests-run
Patch0:         %{name}-v%{version}.dif
Patch1:         0001-killall,pstree-use-clock_gettime-not-uptime.patch
Patch2:         %{name}-22.21-pstree.patch
# PATCH-ADD-SUSE boo#908068, boo#1046237, boo#1046237
# https://gitlab.com/bitstreamout/psmisc/tree/mountinfo
Patch3:         0001-Use-mountinfo-to-be-able-to-use-the-mount-identity.patch
# https://gitlab.com/psmisc/psmisc/-/issues/59
Patch4:         psmisc-gcc15.patch
# https://gitlab.com/psmisc/psmisc/-/issues/57
Patch5:         0001-fuser-Fix-expandpath.patch

%define have_peekfd %ix86 x86_64 ppc ppc64 ppc64le %arm mipsel m68k aarch64 loongarch64

%description
The psmisc package contains utilities for managing processes on your
system: pstree, killall and fuser.  The pstree command displays a tree
structure of all of the running processes on your system.  The killall
command sends a specified signal (SIGTERM if nothing is specified) to
processes identified by name.  The fuser command identifies the PIDs of
processes that are using specified files or filesystems.

%package tests
Summary:        Upstream testsuite for psmisc
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       dejagnu
Requires:       grep
Requires:       sed

%description tests
The upstream psmisc dejagnu testsuite for the installed killall, pslog
and fuser commands.  Run %{_libexecdir}/psmisc-tests/run to execute it.

%lang_package

%prep
%setup -q -n %{name}-v%{version}
%patch -P 1 -p0 -b .uptime
%patch -P 2 -p0 -b .pstree
%patch -P 3 -p0 -b .mntinf
%patch -P 5 -p1 -b .tcp
%patch -P 0 -p0 -b .p0
%patch -P 4 -p1

%build
grep -h src/ po/*.po|\
 sed -r 's/^#: //'|\
 tr ' ' '\n'|\
 sort -t : -k1,1 -u|\
 sed -r 's/:[0-9]+$//' > po/POTFILES.in
echo %version > .tarball-version
autoreconf -fi
CFLAGS="-D_GNU_SOURCE -D_DEFAULT_SOURCE ${RPM_OPT_FLAGS} -pipe -fPIE"
CXXFLAGS="$CFLAGS"
LDFLAGS=-pie
CC=gcc
export CFLAGS CXXFLAGS LDFLAGS CC
%configure	--disable-rpath \
	--with-gnu-ld		\
	%{?with_apparmor:--enable-apparmor} \
	--enable-selinux
make %{?_smp_mflags} CFLAGS="$CFLAGS" "CC=$CC"
make %{?_smp_mflags} CFLAGS="$CFLAGS" "CC=$CC" src/socket_test

%check
make check

%install
make DESTDIR=%{buildroot} install
%if 0%{?suse_version} < 1550
mkdir -p %{buildroot}/bin/
ln -sf %{_bindir}/fuser %{buildroot}/bin/
%endif
%ifnarch %have_peekfd
rm -f %{buildroot}%{_mandir}/man1/peekfd.1*
%endif

# Upstream dejagnu testsuite, pointed at the installed commands
testsdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d "$testsdir/bin" "$testsdir/testsuite"
cp -a testsuite/config testsuite/fuser.test testsuite/killall.test \
      testsuite/pslog.test "$testsdir/testsuite/"
install -m0755 src/socket_test "$testsdir/bin/socket_test"
install -m0755 %{SOURCE1} "$testsdir/run"
for f in "$testsdir/testsuite/config/unix.exp" \
         "$testsdir/testsuite/fuser.test/fuser.exp" \
         "$testsdir/testsuite/killall.test/killall.exp" \
         "$testsdir/testsuite/pslog.test/pslog.exp" ; do
  grep -q '${topdir}src/' "$f" || { echo "topdir src path not found in $f" >&2; exit 1; }
  sed -i 's|${topdir}src/|%{_bindir}/|g' "$f"
done
f="$testsdir/testsuite/config/unix.exp"
grep -q '${topdir}/src/socket_test' "$f" || { echo "socket_test path not found in $f" >&2; exit 1; }
sed -i 's|${topdir}/src/socket_test|%{_libexecdir}/%{name}-tests/bin/socket_test|g' "$f"
grep -q '@BINDIR@' "$testsdir/run" || { echo "BINDIR placeholder not found in run" >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|' "$testsdir/run"

%find_lang psmisc

%files
%defattr (-,root,root,755)
%license COPYING
%if 0%{?suse_version} < 1550
/bin/fuser
%endif
%{_bindir}/fuser
%{_bindir}/killall
%ifarch %have_peekfd
%{_bindir}/peekfd
%endif
%{_bindir}/prtstat
%{_bindir}/pslog
%{_bindir}/pstree
%{_bindir}/pstree.x11
%{_mandir}/man1/fuser.1*
%{_mandir}/man1/killall.1*
%ifarch %have_peekfd
%{_mandir}/man1/peekfd.1*
%endif
%{_mandir}/man1/prtstat.1*
%{_mandir}/man1/pslog.1*
%{_mandir}/man1/pstree.1*

%files tests
%defattr(-,root,root,0755)
%dir %{_libexecdir}/%{name}-tests
%dir %{_libexecdir}/%{name}-tests/bin
%dir %{_libexecdir}/%{name}-tests/testsuite
%{_libexecdir}/%{name}-tests/run
%{_libexecdir}/%{name}-tests/bin/socket_test
%dir %{_libexecdir}/%{name}-tests/testsuite/config
%{_libexecdir}/%{name}-tests/testsuite/config/unix.exp
%dir %{_libexecdir}/%{name}-tests/testsuite/fuser.test
%{_libexecdir}/%{name}-tests/testsuite/fuser.test/fuser.exp
%dir %{_libexecdir}/%{name}-tests/testsuite/killall.test
%{_libexecdir}/%{name}-tests/testsuite/killall.test/killall.exp
%dir %{_libexecdir}/%{name}-tests/testsuite/pslog.test
%{_libexecdir}/%{name}-tests/testsuite/pslog.test/pslog.exp

%files lang -f %{name}.lang

%changelog
