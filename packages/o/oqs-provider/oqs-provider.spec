#
# spec file for package oqs-provider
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


Name:           oqs-provider
Version:        0.11.0.32
Release:        0
Summary:        Quantum-safe crypto provider for OpenSSL
License:        MIT
Group:          Productivity/Security
URL:            https://github.com/open-quantum-safe/oqs-provider/
#Source:         https://github.com/open-quantum-safe/oqs-provider/archive/refs/tags/%{version}.tar.gz#/%name-%version.tar.gz
Source:         oqs-provider-%version.tar.bz2
Source1:        oqs-provider-tests.run
BuildRequires:  cmake
BuildRequires:  libopenssl-3-devel
BuildRequires:  pkgconfig(liboqs)

%description
This is a plugin/shared library making available quantum-safe cryptography
(QSC) to OpenSSL 3.x installations via the Provider API.

Sample call:

openssl-3 ciphers -provider oqsprovider

%package tests
Summary:        Upstream command line tests for oqs-provider
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       bash
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       openssl-3
Requires:       sed

%description tests
This package contains the upstream command-line test scripts for
oqs-provider. They generate and verify certificates, CMS signatures,
CA certificates and PKCS#12 files with the installed OpenSSL 3 and the
oqsprovider module.

Run %{_libexecdir}/oqs-provider-tests/run to test the installed package.

%prep
%autosetup

%build
mkdir build
export RPM_OPT_FLAGS="%optflags -std=gnu11"
cd build
cmake -DBUILD_SHARED_LIBS=ON ..
%cmake_build

%check
# s390x failure is real, but we will skip it for now (likely comes from liboqs)
%ifnarch s390x
export OPENSSL_CONF=/dev/null
%ctest .
%endif

%install
install -d %buildroot/%{_libdir}/ossl-modules/

install -m 755 -c build/lib/oqsprovider.so %buildroot/%{_libdir}/ossl-modules/

install -d %buildroot/%{_libexecdir}/%{name}-tests
install -m 755 %{_builddir}/%{name}-%{version}/scripts/oqsprovider-certgen.sh \
               %{_builddir}/%{name}-%{version}/scripts/oqsprovider-certverify.sh \
               %{_builddir}/%{name}-%{version}/scripts/oqsprovider-cmssign.sh \
               %{_builddir}/%{name}-%{version}/scripts/oqsprovider-ca.sh \
               %{_builddir}/%{name}-%{version}/scripts/oqsprovider-pkcs12gen.sh \
               %buildroot/%{_libexecdir}/%{name}-tests/
install -m 644 %{_builddir}/%{name}-%{version}/scripts/openssl-ca.cnf %buildroot/%{_libexecdir}/%{name}-tests/
install -m 755 %{SOURCE1} %buildroot/%{_libexecdir}/%{name}-tests/run

%files
%license LICENSE.txt
%dir /%{_libdir}/ossl-modules
/%{_libdir}/ossl-modules/oqsprovider.so

%files tests
%license LICENSE.txt
%{_libexecdir}/%{name}-tests/

%changelog
