#
# spec file for package flashrom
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


Name:           flashrom
Version:        1.8.0+git0.90b6b437
Release:        0
Summary:        A universal flash programming utility
License:        GPL-2.0-only
Group:          Development/Tools/Other
URL:            https://www.flashrom.org/
Source0:        %{name}-%{version}.tar.xz
Patch0:         flashrom-tests-disable-lto.patch
# Backport of upstream commit
# 0a5d23d4b8c7cd090eefdf39ebfe1d9a7360c386
# "tests/chip: Move the mock chip for bad status tests to the caller".
Patch1:         flashrom-tests-fix-bad-chip-scope.patch
# PATCH-FIX-UPSTREAM Fix test build with cmocka 2.0
Patch2:         flashrom-cmocka-2.0.patch
BuildRequires:  git
BuildRequires:  meson >= 0.56.0
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(cmocka)
BuildRequires:  pkgconfig(libcrypto)
BuildRequires:  pkgconfig(libftdi1)
BuildRequires:  pkgconfig(libjaylink)
BuildRequires:  pkgconfig(libpci)
BuildRequires:  pkgconfig(libusb)
BuildRequires:  pkgconfig(zlib)
Recommends:     %{name}-doc = %{version}
ExclusiveArch:  %{ix86} x86_64 %{arm} aarch64 riscv64
%if 0%{?suse_version} >= 1600
BuildRequires:  python3-Sphinx
%else
BuildRequires:  python311-Sphinx
%endif

%description
flashrom is a utility for reading, writing, verifying and erasing flash ROM
chips. It's often used to flash BIOS/EFI/coreboot/firmware images in-system
using a supported mainboard, but it also supports flashing of network
cards (NICs), SATA controller cards, and other external devices which can
program flash chips.

It supports a wide range of DIP32, PLCC32, DIP8, SO8/SOIC8, TSOP32, and
TSOP40 chips, which use various protocols such as LPC, FWH, parallel flash,
or SPI.

%package doc
Summary:        Documentation for %{name}
BuildArch:      noarch

%description doc
Documentation files and examples for %{name}.

%package bash-completion
Summary:        Bash Completion for %{name}
Group:          System/Shells
Requires:       %{name} = %{version}
Requires:       bash-completion
Enhances:       (%{name} and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command-line completion support for %{name}.

%package -n libflashrom1
Summary:        A universal flash programming utility
Group:          Development/Tools/Other

%description -n libflashrom1
flashrom is a utility for reading, writing, verifying and erasing flash ROM
chips. It's often used to flash BIOS/EFI/coreboot/firmware images in-system
using a supported mainboard, but it also supports flashing of network
cards (NICs), SATA controller cards, and other external devices which can
program flash chips.

%prep
%autosetup -p1

%package devel
Summary:        A universal flash programming utility
Group:          Development/Tools/Other
Requires:       libflashrom1 = %{version}-%{release}

%description devel
flashrom is a utility for reading, writing, verifying and erasing flash ROM
chips. It's often used to flash BIOS/EFI/coreboot/firmware images in-system
using a supported mainboard, but it also supports flashing of network
cards (NICs), SATA controller cards, and other external devices which can
program flash chips.

This package contains the headers needed to compile against libflashrom.

%build
%meson \
    -Dtests=enabled -Dgenerate_authors_list=disabled
%meson_build

%install
%meson_install
rm %{buildroot}%{_libdir}/libflashrom.a
rm %{buildroot}%{_datadir}/doc/%{name}/html/.buildinfo

%check
%meson_test --verbose

%post -n libflashrom1 -p /sbin/ldconfig
%postun -n libflashrom1 -p /sbin/ldconfig

%files
%license COPYING.rst
%doc README.rst
%{_sbindir}/flashrom
%{_mandir}/man8/flashrom.8%{ext_man}

%files doc
%{_datadir}/doc/%{name}

%files bash-completion
%{_datadir}/bash-completion

%files -n libflashrom1
%{_libdir}/libflashrom.so.1
%{_libdir}/libflashrom.so.1.0.0

%files devel
%{_includedir}/libflashrom.h
%{_libdir}/libflashrom.so
%{_libdir}/pkgconfig/flashrom.pc

%changelog
