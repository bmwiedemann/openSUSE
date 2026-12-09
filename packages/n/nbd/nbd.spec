#
# spec file for package nbd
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


Name:           nbd
Version:        3.27.1
Release:        0
Summary:        Network Block Device Server and Client Utilities
License:        GPL-2.0-or-later
URL:            https://nbd.sourceforge.io/
Source0:        https://github.com/NetworkBlockDevice/nbd/archive/refs/tags/%{name}-%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        %{name}-server.service
Source3:        config.example
Source4:        nbd-server.sysconfig
Source5:        nbd-client.service
Source6:        nbd-tests-run.sh
# PATCH-FIX-UPSTREAM nbd-fix-device-parsing.patch boo#1268185 -- fix nbdtab device parsing in all netlink paths (upstream commit a80304e10e97)
Patch0:         nbd-fix-device-parsing.patch
# PATCH-FIX-UPSTREAM nbd-fix-help-parsing.patch boo#1282852 -- nbd-client -h segfaults: usage_error() was called with a NULL format string (upstream commit 89ba7b537954)
Patch1:         nbd-fix-help-parsing.patch
BuildRequires:  autoconf
BuildRequires:  autoconf-archive
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  docbook-utils-minimal
BuildRequires:  flex
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  systemd-rpm-macros
BuildRequires:  pkgconfig(glib-2.0) >= 2.26.0
BuildRequires:  pkgconfig(gnutls)
BuildRequires:  pkgconfig(libnl-3.0)
Requires(pre):  %fillup_prereq
Requires(pre):  coreutils
%systemd_requires

%description
This package contains nbd-server. It is the server backend for the nbd
network block device driver that's in the Linux kernel.

nbd can be used to have a filesystem stored on another machine. It does
provide a block device, not a file system; so unless you put a
clustering filesystem on top of it, you can't access it simultaneously
from more than one client. Use NFS or a real cluster FS (such as
ocfs2) if you want to do this. nbd-server can export a file (which may
contain a filesystem image) or a partition. Swapping over nbd is
possible as well, though it's said not to be safe against OOM and
should not be used for that case. nbd-server also has a copy-on-write
mode where changes are saved to a separate file and thrown away when
the connection closes.

The package also contains the nbd-client tools, which you need to
configure the nbd devices on the client side.

%if ! 0%{?debug_build} && ! 0%{?asan_build}
%package tests
Summary:        Upstream testsuite for nbd
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils

%description tests
The upstream functional tests for nbd. They exercise the installed
nbd-server and nbd-client over a loopback socket, including config
parsing, copy-on-write, tree files, TLS and the negotiation handshake.

Run %{_libexecdir}/nbd-tests/run to execute the tests and print a
summary line.
%endif

%prep
%autosetup -p1 -n %{name}-%{name}-%{version}

%build
# tarball is the git archive without a pre-generated configure
./autogen.sh
%configure
%make_build

%if ! 0%{?debug_build} && ! 0%{?asan_build}
# Build the upstream test client and its netlink mock. The client is a
# check_PROGRAMS target and the mock is a test-only shared object, so the
# normal build does not produce either and no test runs here.
%make_build -C tests/run nbd-tester-client
%make_build -C tests/run libnl_mock.so
%endif

%install
%make_install

%if ! 0%{?debug_build} && ! 0%{?asan_build}
# Upstream functional tests. The test client is built above; the tests
# and their data come from the same tarball as the tools.
testdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d -m 0755 "$testdir/tests/certs"
install -m 0755 tests/run/nbd-tester-client "$testdir/tests/"
install -m 0755 tests/run/libnl_mock.so "$testdir/tests/"
install -m 0755 tests/run/simple_test "$testdir/tests/simple_test"
install -m 0644 tests/run/integrity-test.tr tests/run/integrityhuge-test.tr "$testdir/tests/"
install -m 0644 tests/run/certs/*.pem tests/run/certs/*.info "$testdir/tests/certs/"
install -m 0755 %{SOURCE6} "$testdir/run"

# Rewrite the build-tree relative tool paths to the installed ones.
f="$testdir/tests/simple_test"
grep -q '\.\./\.\./nbd-server' "$f" || { echo "nbd-server path not in $f" >&2; exit 1; }
grep -q '\.\./\.\./nbd-client' "$f" || { echo "nbd-client path not in $f" >&2; exit 1; }
sed -i 's|\.\./\.\./nbd-server|%{_bindir}/nbd-server|g' "$f"
sed -i 's|\.\./\.\./nbd-client|%{_sbindir}/nbd-client|g' "$f"
sed -i 's#^REALPATH=.*#REALPATH=$(command -v realpath || true)#' "$f"

# The test names come from the upstream build system, not a second list.
tests_list=$(sed -e ':a' -e '/\\$/N; s/\\\n/ /; ta' tests/run/Makefile.am | sed -n 's/^TESTS = //p')
test -n "$tests_list" || { echo "empty TESTS list" >&2; exit 1; }
echo $tests_list > "$testdir/tests.list"
%endif

# install systemd unit
install -D -p -m 0644  %{SOURCE5} \
  %{buildroot}/%{_unitdir}/%{name}@.service
install -D -p -m 0644  %{SOURCE1} \
  %{buildroot}/%{_unitdir}/%{name}-server.service
ln -s %{_sbindir}/service %{buildroot}%{_sbindir}/rc%{name}-server

# autoload nbd module
install -d -m 755 %{buildroot}%{_prefix}/lib/modules-load.d/
echo "nbd" > %{buildroot}%{_prefix}/lib/modules-load.d/%{name}.conf

#echo "#Port	file	options" > $RPM_BUILD_ROOT/etc/nbd-server.conf
mkdir -p %{buildroot}%{_sysconfdir}/nbd-server
touch %{buildroot}%{_sysconfdir}/nbd-server/config
touch %{buildroot}%{_sysconfdir}/nbd-server/allow
install -D -p -m 0644 %{SOURCE3} %{buildroot}%{_sysconfdir}/nbd-server/config.example
install -D -p -m 0644 %{SOURCE4} %{buildroot}%{_fillupdir}/sysconfig.%{name}-server

%post
%service_add_post %{name}-server.service
%fillup_only -n nbd-server
if test -e %{_sysconfdir}/nbd-server.conf; then
  # Do we have to create a generic section?
  unset generic
  if test -e %{_sysconfdir}/nbd-server/config; then generic=1; fi
  grep -vE '^(#|[[:blank:]]*$)' %{_sysconfdir}/nbd-server.conf |
  while read port file opts; do
    if test -z "$generic"; then
      cat >%{_sysconfdir}/nbd-server/config <<-EOF

	[generic]
	   # No generic options yet

	EOF
      generic=1
    fi
    FN=${file%/*}
    nm="cvt.$port.${FN##*/}.${file##*/}"
    echo " ... convert $port $file $opts -> $nm"
    %{_bindir}/nbd-server $port $file $opts -o "$nm" >> %{_sysconfdir}/nbd-server/config
  done
  mv %{_sysconfdir}/nbd-server.conf %{_sysconfdir}/nbd-server.conf.converted
fi

%postun
%service_del_postun %{name}-server.service

%pre
%service_add_pre %{name}-server.service

%preun
%service_del_preun %{name}-server.service

%files
%{_sbindir}/nbd-client
%{_bindir}/nbd-server
%{_bindir}/nbd-trdump
%{_bindir}/nbd-trplay
%{_sbindir}/min-nbd-client
%{_sbindir}/rcnbd-server
%{_unitdir}/%{name}@.service
%{_unitdir}/%{name}-server.service
%{_mandir}/man1/nbd-server.1%{?ext_man}
%{_mandir}/man1/nbd-trdump.1%{?ext_man}
%{_mandir}/man1/nbd-trplay.1%{?ext_man}
%{_mandir}/man5/nbd-server.5%{?ext_man}
%{_mandir}/man8/nbd-client.8%{?ext_man}
%{_mandir}/man5/nbdtab.5%{?ext_man}
%doc README.md
%dir %{_sysconfdir}/nbd-server
%ghost %config(noreplace) %{_sysconfdir}/nbd-server/config
%ghost %config(noreplace) %{_sysconfdir}/nbd-server/allow
%config %{_sysconfdir}/nbd-server/config.example
%dir %{_prefix}/lib/modules-load.d/
%{_prefix}/lib/modules-load.d/nbd.conf
%{_fillupdir}/sysconfig.%{name}-server

%if ! 0%{?debug_build} && ! 0%{?asan_build}
%files tests
%dir %{_libexecdir}/%{name}-tests
%{_libexecdir}/%{name}-tests/run
%{_libexecdir}/%{name}-tests/tests.list
%dir %{_libexecdir}/%{name}-tests/tests
%dir %{_libexecdir}/%{name}-tests/tests/certs
%{_libexecdir}/%{name}-tests/tests/simple_test
%{_libexecdir}/%{name}-tests/tests/nbd-tester-client
%{_libexecdir}/%{name}-tests/tests/libnl_mock.so
%{_libexecdir}/%{name}-tests/tests/integrity-test.tr
%{_libexecdir}/%{name}-tests/tests/integrityhuge-test.tr
%{_libexecdir}/%{name}-tests/tests/certs/*.pem
%{_libexecdir}/%{name}-tests/tests/certs/*.info
%endif

%changelog
