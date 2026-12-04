#
# spec file for package fping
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


Name:           fping
Version:        5.5
Release:        0
Summary:        A program to ping multiple hosts
License:        MIT
Group:          Productivity/Networking/Diagnostic
URL:            http://www.fping.org
Source:         http://fping.org/dist/%{name}-%{version}.tar.gz
Source2:        http://fping.org/dist/%{name}-%{version}.tar.gz.asc
Source3:        http://david.schweikert.ch/gpg-pubkey.txt#/%{name}.keyring
%if 0%{?suse_version} >= 1500
Requires(pre):  permissions
%endif

%if 0%{?suse_version} >= 1699
# Tumbleweed only: Leap 16 does not ship perl(Test::Command).
BuildRequires:  netcfg
BuildRequires:  perl(App::Prove)
BuildRequires:  perl(Test::Command)
%endif

%description
FPing is a ping-like program that uses the Internet Control Message
Protocol (ICMP) echo request to determine if a target host is
responding. FPing differs from ping in that you can specify any number
of targets on the command line or specify a file containing a list of
targets to ping. Instead of sending pings to one target until it times
out or replies, FPing sends a ping packet and moves on to the next
target in a round-robin fashion.

In the default mode, if a target replies, it is noted and removed from
the list of targets to check. If a target does not respond within a
certain time limit or retry limit, it is designated as unreachable.
FPing also supports sending a specified number of pings to a target or
looping indefinitely (as in ping).

Unlike ping, FPing is meant to be used in scripts. Its output is
designed to be easy to parse.

%prep
%autosetup

%build
%configure \
	--enable-safe-limits
%make_build

%check
%if 0%{?suse_version} >= 1699
# The OBS build environment has no networking.
export SKIP_IPV6=1
export PATH="%{_builddir}/%{name}-%{version}/src:$PATH"
prove -v \
	ci/test-01-basics.pl \
	ci/test-02-help.pl \
	ci/test-03-forbidden.pl \
	ci/test-06-options-f-h.pl \
	ci/test-10-option-u-x.pl \
	ci/test-11-unpriv.pl \
	ci/test-12-option-type.pl \
	ci/test-14-ping-internet-hosts.pl \
	ci/test-15-netdata.pl \
	ci/test-issue-377.pl \
	ci/test-issue-56.pl \
	ci/test-issue-58.pl
%endif

%install
%make_install

%files
%doc CHANGELOG.md
%if 0%{?suse_version} >= 1500
%license COPYING
%verify(not mode caps) %attr(0755,root,root) %{_sbindir}/fping
%else
%license COPYING
%{_sbindir}/fping
%endif
%{_mandir}/man8/fping.8%{?ext_man}

%changelog
