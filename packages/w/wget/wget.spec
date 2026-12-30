#
# spec file for package wget
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%bcond_with	regression_tests
Name:           wget
Version:        1.25.0
Release:        0
Summary:        A Tool for Mirroring FTP and HTTP Servers
License:        GPL-3.0-or-later
Group:          Productivity/Networking/Web/Utilities
URL:            https://www.gnu.org/software/wget/
Source:         https://ftp.gnu.org/gnu/wget/%{name}-%{version}.tar.gz
Source1:        https://ftp.gnu.org/gnu/wget/%{name}-%{version}.tar.gz.sig
# From https://savannah.gnu.org/project/release-gpgkeys.php?group=wget&download=1
Source2:        %{name}.keyring
Patch0:         wgetrc.patch
Patch1:         wget-1.14-no-ssl-comp.patch
# PATCH-FIX-OPENSUSE fix pod syntax for perl 5.18 coolo@suse.de
Patch2:         wget-fix-pod-syntax.diff
Patch3:         wget-errno-clobber.patch
Patch4:         remove-env-from-shebang.patch
Patch5:         wget-do-not-propagate-credentials.patch
#PATCH-FIX-UPSTREAM commit 37a40fcb450153f69537c7cbc2a7a4fb0b6f7826
Patch6:         CVE-2026-58469.patch
#PATCH-FIX-UPSTREAM commit 43d3ba9336bc94937e6fae2365c6ffd30c34ffcf
Patch7:         CVE-2026-58470.patch
#PATCH-FIX-UPSTREAM commit c2640fe5171c59f87c58dc9fcb195b2d18b010ee
Patch8:         CVE-2026-58471.patch
#PATCH-FIX-UPSTREAM commit dd692d9cea5335b181d877ae917fe6e75587a812
Patch9:         CVE-2026-58472.patch
#PATCH-FIX-UPSTREAM commit 4f85853f641863d5915786a8413e1a213726a62b
Patch10:        CVE-2026-15146.patch
#PATCH-FIX-UPSTREAM commit aaf77cb98e4c7ba4d775923444e5f0d93ae0e5d3
Patch11:        Fix-segfault-in-retrieve_from_metalink-when-a-metalink.patch
#PATCH-FIX-UPSTREAM commit e9697d98e7249b0f68a6be040a4f3dcc5bc101fa
Patch12:        CVE-2026-16599.patch
BuildRequires:  makeinfo
BuildRequires:  pkgconfig >= 0.9.0
BuildRequires:  pkgconfig(gpgme) >= 0.4.2
BuildRequires:  pkgconfig(libcares)
BuildRequires:  pkgconfig(libcrypto)
BuildRequires:  pkgconfig(libidn2) >= 0.14.0
BuildRequires:  pkgconfig(libmetalink)
BuildRequires:  pkgconfig(libpcre2-8)
# px_proxy_factory_free_proxies added in 0.4.16
BuildRequires:  pkgconfig(libproxy-1.0) >= 0.4.16
BuildRequires:  pkgconfig(libpsl)
BuildRequires:  pkgconfig(uuid)
%if %{with regression_tests}
# For the Testsuite
BuildRequires:  perl-HTTP-Daemon
BuildRequires:  perl-IO-Socket-SSL
%endif

%description
Wget enables you to retrieve WWW documents or FTP files from a server.
This can be done in script files or via the command line.

%lang_package

%package tests
Summary:        Upstream testsuite for wget
Requires:       %{name} = %{version}-%{release}
Requires:       perl
Requires:       perl-HTTP-Daemon
Requires:       perl-IO-Socket-SSL
BuildArch:      noarch

%description tests
The unmodified upstream functional testsuite (tests/*.px) for wget. It runs
the installed wget against local HTTP, FTP and HTTPS test servers.

The tests write into the current directory, so run them from a scratch one:

  d=$(mktemp -d) && cd "$d"
  export WGET_PATH=%{_bindir}/wget WGETRC= SYSTEM_WGETRC=
  export srcdir=%{_libexecdir}/%{name}-tests
  for t in "$srcdir"/Test-*.px; do
    perl -I"$srcdir" "$t" >/dev/null 2>&1 && echo "ok   $t" || echo "FAIL $t"
  done

Skipped tests (exit status 77 in upstream "make check") are reported as FAIL
here. Rerun a single test without the redirections to see its output.

%prep
%autosetup -p1

%build
%configure \
	--with-ssl=openssl \
	--with-cares \
	--with-metalink \
	--enable-libproxy \
	%{nil}
%make_build
sed -i 's/\/usr\/bin\/env perl -w/\/usr\/bin\/perl -w/' util/rmold.pl

%check
%if %{with regression_tests}
%make_build -C tests/ check
%endif

%install
%make_install
%find_lang %{name} --all-name %{?no_lang_C}
install -d %{buildroot}%{_libexecdir}/%{name}-tests
install -m 0644 tests/*.pm tests/Test-*.px %{buildroot}%{_libexecdir}/%{name}-tests/
cp -a tests/certs %{buildroot}%{_libexecdir}/%{name}-tests/
# Only needed to regenerate the certificates, not to run the tests
rm -f %{buildroot}%{_libexecdir}/%{name}-tests/certs/{README,create-certs.sh,*-template.txt,*.conf.in}

%files
%license COPYING
%doc AUTHORS NEWS README MAILING-LIST
%doc doc/sample.wgetrc util/rmold.pl
%{_mandir}/*/wget*
%{_infodir}/wget*
%config(noreplace) %{_sysconfdir}/wgetrc
%{_bindir}/*

%files tests
%license COPYING
%{_libexecdir}/%{name}-tests/

%files lang -f %{name}.lang
%license COPYING

%changelog
