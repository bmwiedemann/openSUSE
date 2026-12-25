#
# spec file for package openconnect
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


%define libname libopenconnect5
Name:           openconnect
Version:        9.21
Release:        0
Summary:        Client for Cisco AnyConnect VPN
License:        LGPL-2.1-or-later
Group:          Productivity/Networking/Security
URL:            http://www.infradead.org/openconnect.html
#Git-Web:       https://gitlab.com/openconnect/openconnect
Source0:        ftp://ftp.infradead.org/pub/%{name}/%{name}-%{version}.tar.gz
Source1:        vpnc-script
Source2:        openconnect-tests-run
Source98:       ftp://ftp.infradead.org/pub/%{name}/%{name}-%{version}.tar.gz.asc#/%{name}-%{version}.tar.gz.sig
Source99:       %{name}.keyring
BuildRequires:  groff-full
BuildRequires:  libtomcrypt-devel
BuildRequires:  pkgconfig
BuildRequires:  python3-base
BuildRequires:  python3-xml
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gnutls) >= 3.2.10
BuildRequires:  pkgconfig(krb5)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(libpcsclite)
BuildRequires:  pkgconfig(libproxy-1.0)
BuildRequires:  pkgconfig(libpskc)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(socket_wrapper)
BuildRequires:  pkgconfig(stoken)
BuildRequires:  pkgconfig(uid_wrapper)

%description
This package provides a multi-protocol client for a number of SSL
VPNs, such as:

* Cisco's "AnyConnect" VPN (HTTPS/DTLS) supported by the ASA5500 Series,
  by IOS 12.4(9)T or later on Cisco SR500, 870, 880, 1800, 2800, 3800,
  7200 Series and Cisco 7301 Routers, and probably others.
* Array Networks AG SSL VPN
* Juniper SSL VPN
* Pulse Connect Secure
* Palo Alto Networks GlobalProtect SSL VPN
* F5 Big-IP SSL VPN
* Fortinet Fortigate SSL VPN

%package -n %{libname}
Summary:        Libraries for %{name}
Group:          System/Libraries

%description -n %{libname}
This package provides a multi-protocol client for a number of SSL
VPNs, including Cisco's "AnyConnect" VPN.

%package devel
Summary:        Development files and headers for %{name}
Group:          Development/Libraries/C and C++
Requires:       %{libname} = %{version}

%description devel
This package provides a multi-protocol client for a number of SSL
VPNs, including Cisco's "AnyConnect" VPN.

This packages provides development files and headers needed to build
packages against openconnect.

%package doc
Summary:        Documentation for %{name}
Group:          Documentation/HTML
Recommends:     %{name} = %{version}
BuildArch:      noarch

%description doc
This package provides a multi-protocol client for a number of SSL
VPNs, including Cisco's "AnyConnect" VPN.

This packages provides documentation and help files for openconnect.

%package bash-completion
Summary:        Bash Completion for %{name}
Group:          Productivity/Networking/Security
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (openconnect and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash completion script for %{name}.

%package tests
Summary:        Upstream functional testsuite for %{name}
Group:          Productivity/Networking/Security
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       curl
Requires:       grep
Requires:       ocserv
Requires:       python3-Flask
Requires:       python3-pyOpenSSL
Requires:       python3-xmltodict
Requires:       sed
Requires:       socket_wrapper
Requires:       uid_wrapper
Requires:       locale(glibc:cs_CZ)
Requires:       locale(glibc:cs_CZ.utf8)
BuildArch:      noarch

%description tests
This package provides the upstream functional testsuite for %{name}.
It drives the installed openconnect client against the fake VPN
servers shipped with the tests. Run it with
/usr/libexec/%{name}-tests/run

%lang_package

%prep
%autosetup -p1

%build
%configure \
  --docdir=%{_docdir}/%{name} \
  --disable-silent-rules \
  --with-vpnc-script=%{_sysconfdir}/openconnect/vpnc-script \
  --with-gnutls \
  --without-openssl --without-openssl-version-check \
  --without-gnutls-version-check \
  --with-lz4 \
  --with-libproxy \
  --with-stoken \
  --with-libpcsclite \
  --with-libpskc \
  --with-gssapi
%make_build

%install
%make_install
# do not install androit script
rm %{buildroot}%{_libexecdir}/%{name}/*android.sh
# remove py2 only script due to python2 removal
rm %{buildroot}%{_libexecdir}/%{name}/tncc-wrapper.py
install -D -m0644 %{SOURCE1} %{buildroot}/%{_sysconfdir}/openconnect/vpnc-script

find %{buildroot} -type f -name "*.la" -delete -print
%find_lang %{name}
%if %{suse_version} >= 1600
%python3_fix_shebang_path %{buildroot}%{_libexecdir}/openconnect/*
%endif

# upstream functional tests: ship the tests that run against the
# installed client without root, real network or hardware.
t=%{buildroot}%{_libexecdir}/%{name}-tests/tests
install -d %{buildroot}%{_libexecdir}/%{name}-tests
cp -a tests "$t"
rm -rf "$t"/.libs "$t"/.deps
rm -f "$t"/Makefile.am "$t"/Makefile.in "$t"/Makefile \
      "$t"/config.log "$t"/config.status "$t"/stamp-h1 "$t"/test-driver \
      "$t"/*.c "$t"/*.o "$t"/*.lo "$t"/*.la "$t"/suppressions.lsan \
      "$t"/serverhash "$t"/lzstest "$t"/seqtest "$t"/buftest \
      "$t"/bad_dtls_test "$t"/ns.sh "$t"/swtpm-perm.state \
      "$t"/fake-pulse-server.py "$t"/softhsm2.conf.in \
      "$t"/configs/test-user-cert.config "$t"/configs/test-user-pass.config
rm -f "$t"/dtls-psk "$t"/sigterm "$t"/pulse-ping "$t"/ppp-over-tls \
      "$t"/ppp-over-tls-sync "$t"/auth-swtpm "$t"/auth-hwtpm \
      "$t"/auth-pkcs11 "$t"/symbols
rm -rf "$t"/softhsm "$t"/scripts
rm -f "$t"/configs/test-dtls-psk.config "$t"/configs/*.prm
rm -f "$t"/certs/swtpm-* "$t"/certs/*-swtpm.pem "$t"/certs/dsa-* "$t"/certs/ca-key.pem \
      "$t"/certs/user-key-md5-des-sha1.p12 \
      "$t"/certs/user-key-aes256-cbc-md5-des-sha256.p12 \
      "$t"/certs/user-key-pkcs8-pbes1-md5-des.pem \
      "$t"/certs/user-key-pkcs8-pbes1-md5-des.der \
      "$t"/certs/user-key-pkcs8-pbes2-sha256.pem \
      "$t"/certs/user-key-pkcs8-pbes2-sha256.der
for f in "$t"/fake-*.py; do
  grep -q '^#!/usr/bin/env python3' "$f" || { echo "$f: unexpected shebang" >&2; exit 1; }
  sed -i '1s|^#!/usr/bin/env python3|#!/usr/bin/python3|' "$f"
done
# common.sh is sourced but carries a shebang; rpmlint wants it executable.
chmod 0755 "$t/common.sh"
install -D -m0755 %{SOURCE2} %{buildroot}%{_libexecdir}/%{name}-tests/run
sed -i 's|@OPENCONNECT_BINDIR@|%{_sbindir}|g' %{buildroot}%{_libexecdir}/%{name}-tests/run
grep -q 'OPENCONNECT=%{_sbindir}/openconnect' %{buildroot}%{_libexecdir}/%{name}-tests/run || {
  echo "openconnect path not substituted in run" >&2; exit 1; }

%check
%make_build check

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files
%dir %{_libexecdir}/%{name}
%{_libexecdir}/%{name}/*.{py,sh}
%{_mandir}/man8/*
%{_sbindir}/openconnect
%dir %{_sysconfdir}/openconnect
%config %attr(0755,root,root) %{_sysconfdir}/openconnect/vpnc-script

%files -n %{libname}
%license COPYING.LGPL
%{_libdir}/libopenconnect.so.*

%files devel
%{_includedir}/openconnect.h
%{_libdir}/libopenconnect.so
%{_libdir}/pkgconfig/openconnect.pc

%files doc
%doc AUTHORS TODO
%dir %{_docdir}/%{name}
%dir %{_docdir}/%{name}/styles
%dir %{_docdir}/%{name}/images
%dir %{_docdir}/%{name}/inc
%doc %{_docdir}/%{name}/*.html
%doc %{_docdir}/%{name}/styles/main.css
%doc %{_docdir}/%{name}/images/*.png
%doc %{_docdir}/%{name}/images/*.svg
%doc %{_docdir}/%{name}/inc/*.tmpl

%files bash-completion
%{_datadir}/bash-completion/completions/openconnect

%files tests
%license COPYING.LGPL
%{_libexecdir}/%{name}-tests/

%files lang -f %{name}.lang

%changelog
