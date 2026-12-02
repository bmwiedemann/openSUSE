#
# spec file for package zsnes
#
# Copyright (c) 2026 SUSE LLC
# Copyright (c) 2013 Stefan Elser <stefan@fam-elser.de>
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself.
#

# Upstream code currently triggers LTO type-mismatch warnings.
%global _lto_cflags %{nil}
%ifarch %{ix86}
%global zsnes_cpu x86
%global zsnes_bits 32
%elifarch x86_64
%global zsnes_cpu x86
%global zsnes_bits 64
%elifarch aarch64
%global zsnes_cpu arm64
%global zsnes_bits 64
%elifarch riscv64
%global zsnes_cpu riscv64
%global zsnes_bits 64
%else
%{error:Unsupported architecture %{_target_cpu}}
%endif
Name:           zsnes
Version:        2.3.8
Release:        0
Summary:        Super Nintendo emulator
License:        GPL-2.0-only AND MIT AND CC0-1.0
URL:            https://github.com/xyproto/zsnes
Source:         https://github.com/xyproto/zsnes/archive/refs/tags/%{version}/%{name}-%{version}.tar.gz
BuildRequires:  gcc
BuildRequires:  hicolor-icon-theme
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  python3
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(sdl3)
ExclusiveArch:  %{ix86} x86_64 aarch64 riscv64

%description
ZSNES is a Super Nintendo emulator. This fork ports the original
32-bit assembly code to C and supports modern systems.

%prep
%autosetup

%build
export CFLAGS="%{optflags} -U_FORTIFY_SOURCE -fno-strict-aliasing"
%make_build CPU=%{zsnes_cpu} BITS=%{zsnes_bits} OPT_FLAGS=

%install
%make_install CPU=%{zsnes_cpu} BITS=%{zsnes_bits} OPT_FLAGS= PREFIX=%{_prefix}

%check
%make_build -C test run CPU=%{zsnes_cpu} BITS=%{zsnes_bits} BITFLAG= PBUILD_TARGET= OPT_FLAGS=

%files
%license COPYING
%doc README.md
%{_bindir}/zsnes
%{_datadir}/applications/io.github.xyproto.zsnes.desktop
%{_datadir}/icons/hicolor/*/apps/io.github.xyproto.zsnes.png
%{_datadir}/metainfo/io.github.xyproto.zsnes.metainfo.xml
%{_mandir}/man1/zsnes.1%{?ext_man}

%changelog
