#
# spec file for package tpm2-pkcs11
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


%define so_ver  0
%define pythons python3
Name:           tpm2-pkcs11
Version:        1.10.1
Release:        0
Summary:        A PKCS#11 interface for TPM2 hardware
License:        BSD-2-Clause
Group:          Productivity/Security
URL:            https://github.com/tpm2-software/tpm2-pkcs11
Source0:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.gz
Source1:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.gz.asc
Source2:        %{name}.keyring
Source3:        %{name}-tests.run
Source4:        %{name}.rpmlintrc
BuildRequires:  autoconf
BuildRequires:  autoconf-archive >= 2017.03.21
BuildRequires:  automake
BuildRequires:  fdupes
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-generators
BuildRequires:  python3-PyYAML
BuildRequires:  python3-base
BuildRequires:  python3-cryptography
BuildRequires:  python3-pip
BuildRequires:  python3-pyasn1-modules
# configure checks for the pkcs11 module since 1.10 (unless --disable-ptool-checks)
BuildRequires:  python3-python-pkcs11
BuildRequires:  python3-setuptools
BuildRequires:  python3-tpm2-pytss
BuildRequires:  python3-wheel
BuildRequires:  tpm2.0-tools
BuildRequires:  pkgconfig(libcrypto) >= 1.0.2g
BuildRequires:  pkgconfig(p11-kit-1)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(tss2-esys) >= 2.0
BuildRequires:  pkgconfig(tss2-mu)
BuildRequires:  pkgconfig(tss2-rc)
BuildRequires:  pkgconfig(tss2-tctildr)
BuildRequires:  pkgconfig(yaml-0.1)
# Required for testing
BuildRequires:  pkgconfig(cmocka)
BuildRequires:  dbus-1-daemon
# Merge both subpackages
Provides:       libtpm2_pkcs11-0 = %{version}
Obsoletes:      libtpm2_pkcs11-0 < %{version}
Provides:       tpm2-pkcs11-devel = %{version}
Obsoletes:      tpm2-pkcs11-devel < %{version}
%{?python_enable_dependency_generator}

%description
tpm2-pkcs11 is a plugin shared library implementing the PKCS #11
Cryptographic Token Interface (Cryptoki) C API atop of TPM2 devices.

%dnl "make install" copies no .h files, a strong indicator that this project is
%dnl an (SLPP-exempt) plugin rather than a "normal" shared library.

%package tests
Summary:        Upstream testsuite for tpm2-pkcs11
Requires:       %{name} = %{version}-%{release}
# The harness starts a private software TPM and its access broker on a
# per-test D-Bus session.
Requires:       dbus-1-daemon
Requires:       libtss2-tcti-swtpm0
Requires:       libtss2-tcti-tabrmd0
Requires:       swtpm
Requires:       tpm2.0-abrmd
Requires:       tpm2.0-tools
# OpenSSL adapter used by the setup script and the openssl based tests.
Requires:       tpm2-openssl
# Tools the tests drive, and commands the runner and scripts call.
Requires:       bash
Requires:       coreutils
Requires:       diffutils
Requires:       expect
Requires:       gawk
Requires:       gnutls
Requires:       grep
Requires:       iproute2
Requires:       mozilla-nss-tools
Requires:       opensc
Requires:       openssh
Requires:       openssl
Requires:       python3-python-pkcs11
Requires:       sed
Requires:       sqlite3
Requires:       which
Requires:       xxd

%description tests
Upstream integration tests for tpm2-pkcs11. They exercise the installed
PKCS#11 module and the installed tpm2_ptool against a software TPM, driven
by the upstream test harness.

Run them with:

    /usr/libexec/tpm2-pkcs11-tests/run

%prep
%autosetup

%build
autoreconf -fiv
%configure --disable-static --enable-unit
%make_build
cd tools
%pyproject_wheel

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print
mkdir -p %{buildroot}%{_sysconfdir}/tpm2_pkcs11
cd tools
%pyproject_install
%fdupes %{buildroot}

cd %{_builddir}/%{name}-%{version}
tdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d -m 0755 "$tdir" "$tdir/test/integration/scripts" "$tdir/test/integration/fixtures"
install -m 0755 %{SOURCE3} "$tdir/run"
sed -i 's|@PKCS11MODULE@|%{_libdir}/pkcs11/libtpm2_pkcs11.so.0|' "$tdir/run"
install -m 0755 test/integration/scripts/int-test-funcs.sh \
    test/integration/scripts/int-test-setup.sh "$tdir/test/integration/scripts/"
install -m 0644 test/integration/scripts/create_pkcs_store.sh \
    test/integration/scripts/helpers.sh "$tdir/test/integration/scripts/"
cp -a test/integration/fixtures/. "$tdir/test/integration/fixtures/"
install -m 0755 test/integration/*.sh test/integration/*.nosetup \
    "$tdir/test/integration/"
sed -i 's|^#! */usr/bin/env bash$|#!/usr/bin/bash|' \
    "$tdir"/test/integration/*.sh "$tdir"/test/integration/*.nosetup \
    "$tdir"/test/integration/scripts/*.sh
if grep -rq '^#! */usr/bin/env' "$tdir"; then
    echo "an installed script still uses /usr/bin/env" >&2
    exit 1
fi

%check
%make_build check

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%license LICENSE
%doc docs/*
%dir %{_datadir}/p11-kit/modules
%dir %{_datadir}/p11-kit
%dir %{_libdir}/pkcs11
%{_datadir}/p11-kit/modules/tpm2_pkcs11.module
%{_sysconfdir}/tpm2_pkcs11
%{_bindir}/tpm2_ptool
%{python_sitelib}/tpm2_pkcs11
%{python_sitelib}/tpm2_pkcs11_tools-*.dist-info
%{_libdir}/pkcs11/libtpm2_pkcs11.so.%{so_ver}*
%{_libdir}/pkcs11/libtpm2_pkcs11.so
%{_libdir}/pkgconfig/tpm2-pkcs11.pc

%files tests
%license LICENSE
%{_libexecdir}/%{name}-tests

%changelog
