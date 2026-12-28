#
# spec file for package sbsigntools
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


Name:           sbsigntools
Summary:        Canonical EFI binary signing tools
License:        GPL-3.0-only
Version:        0.9.5
Release:        0
URL:            http://git.kernel.org/pub/scm/linux/kernel/git/jejb/sbsigntools.git
Source:         %{name}-%{version}.tar.gz
Source1:        sbsigntools-tests.run
Source2:        sbsigntools-rpmlintrc
Patch0:         test-binary-format.patch
# fix gcc16 build failure
Patch1:         sbsigntools-gcc16.patch
# PATCH-FIX-UPSTREAM sbsigntools-objcopy-format.patch dimstar@opensuse.org -- Use -O instead of --target for objcopy
Patch2:         sbsigntools-objcopy-format.patch
BuildRequires:  binutils-devel
BuildRequires:  libuuid-devel
BuildRequires:  openssl-devel
%if 0%{?suse_version}
BuildRequires:  gnu-efi
BuildRequires:  pkg-config
%else
BuildRequires:  gnu-efi-devel
BuildRequires:  pkgconfig
%endif
BuildRequires:  automake
BuildRequires:  git
BuildRequires:  help2man

%description
This package installs tools which can cryptographically sign EFI
binaries and drivers.

%package tests
Summary:        Upstream testsuite for sbsigntools
Requires:       %{name} = %{version}-%{release}
Requires:       bash
Requires:       binutils
Requires:       coreutils
Requires:       gawk
Requires:       grep
Requires:       openssl
Requires:       sed
Requires:       util-linux

%description tests
This package contains the upstream testsuite for sbsigntools. Run
/usr/libexec/sbsigntools-tests/run to exercise the installed signing
tools.

%prep
%autosetup -p1

# Needed for tests/test.elf which is linked by calling ld directly
%global _lto_cflags %{?_lto_cflags} -ffat-lto-objects

%build
NOCONFIGURE=1 ./autogen.sh
CFLAGS="%optflags -Wno-error=maybe-uninitialized"
%configure
%make_build
# Build the EFI test image that the tests subpackage ships; the suite
# itself only runs in the check section.
%make_build -C tests test.pecoff

%check
%make_build check

%install
%make_install
install -d %{buildroot}%{_libexecdir}/sbsigntools-tests
for f in test-wrapper.sh test.pecoff \
	sign-verify.sh sign-verify-detached.sh sign-detach-verify.sh sign-attach-verify.sh \
	sign-missing-image.sh sign-missing-cert.sh sign-missing-key.sh verify-missing-image.sh \
	verify-missing-cert.sh sign-invalidattach-verify.sh resign-warning.sh reattach-warning.sh \
	cert-table-header.sh detach-remove.sh; do
	test -f "tests/$f" || { echo "missing tests/$f" >&2; exit 1; }
done
cp -p tests/*.sh tests/test.pecoff %{buildroot}%{_libexecdir}/sbsigntools-tests/
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/sbsigntools-tests/run
f=%{buildroot}%{_libexecdir}/sbsigntools-tests/test-wrapper.sh
grep -q '^bindir="\$datadir/../src"' "$f" || { echo "bindir= not in $f" >&2; exit 1; }
sed -i 's|^bindir=.*|bindir="%{_bindir}"|' "$f"
chmod 0755 %{buildroot}%{_libexecdir}/sbsigntools-tests/*.sh

%files
%license COPYING
%{_bindir}/sbattach
%{_bindir}/sbkeysync
%{_bindir}/sbsiglist
%{_bindir}/sbsign
%{_bindir}/sbvarsign
%{_bindir}/sbverify
%{_mandir}/man1/sbattach.1%{?ext_man}
%{_mandir}/man1/sbkeysync.1%{?ext_man}
%{_mandir}/man1/sbsiglist.1%{?ext_man}
%{_mandir}/man1/sbsign.1%{?ext_man}
%{_mandir}/man1/sbvarsign.1%{?ext_man}
%{_mandir}/man1/sbverify.1%{?ext_man}

%files tests
%license COPYING
%{_libexecdir}/sbsigntools-tests/

%changelog
