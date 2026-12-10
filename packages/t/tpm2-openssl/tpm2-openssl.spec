#
# spec file for package tpm2-openssl
#
# Copyright (c) 2025 SUSE LLC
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


%define _MODULES_DIR %(pkg-config --variable=modulesdir libcrypto)

Name:           tpm2-openssl
Version:        1.3.0
Release:        0
Summary:        OpenSSL 3 Engine for TPM2 devices
License:        BSD-3-Clause
Group:          Productivity/Security
URL:            https://github.com/tpm2-software
Source0:        %{url}/%{name}/releases/download/%{version}/%{name}-%{version}.tar.gz
Source1:        %{url}/%{name}/releases/download/%{version}/%{name}-%{version}.tar.gz.asc
Source2:        tpm2-openssl.keyring
BuildRequires:  autoconf-archive
BuildRequires:  libgcrypt-devel
BuildRequires:  libtool
BuildRequires:  pkgconfig
%if 0%{?suse_version} > 1500
BuildRequires:  curl
BuildRequires:  dbus-1-daemon
BuildRequires:  libtss2-tcti-swtpm0
BuildRequires:  libtss2-tcti-tabrmd0
BuildRequires:  openssl
BuildRequires:  procps
BuildRequires:  swtpm
BuildRequires:  tpm2.0-abrmd
BuildRequires:  tpm2.0-tools
%endif
BuildRequires:  pkgconfig(libcrypto) >= 3
BuildRequires:  pkgconfig(tss2-esys) >= 3.2.0
BuildRequires:  pkgconfig(tss2-rc) >= 3.2.0
BuildRequires:  pkgconfig(tss2-tctildr)
Conflicts:      openssl_tpm2_engine

%description
Makes the TPM 2.0 accessible via the standard OpenSSL API and command-line tools, so
one can add TPM support to (almost) any OpenSSL 3.x based application.

%prep
%autosetup

%build
autoreconf -fvi
%configure
%make_build
%if 0%{?suse_version} > 1500
%make_build check TESTS=
%endif

%install
%make_install
# Remove libtool archives
find %{buildroot} -type f -name "*.la" -delete -print

%if 0%{?suse_version} > 1500
%check
# The tests need a TPM. Use the upstream harness, which starts swtpm with
# tpm2-abrmd as the resource manager and runs make check.
export PATH="%{_sbindir}:$PATH"
./test/run-with-simulator swtpm skip-build
%endif

%files
%doc README.md
%license LICENSE
%{_MODULES_DIR}/tpm2.so

%changelog
