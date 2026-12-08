#
# spec file for package WinUAE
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

Name:           WinUAE
Version:        0.0.0+20261201_d2006145
Release:        0
Summary:        Ubiquitous Amiga Emulator
License:        GPL-2.0-only
URL:            https://github.com/reinauer/WinUAE
Source0:        WinUAE-%{version}.tar.gz
Source1:        https://www.7-zip.org/a/lzma1604.7z
BuildRequires:  7zip
BuildRequires:  cmake
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  lua54-devel
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(flac)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(sdl3)
BuildRequires:  pkgconfig(zlib)

%description
Unix port of the popular WinUAE Amiga Emulator.

%prep
%autosetup -p1 -n %{name}-%{version}
mkdir %{_builddir}/lzma-sdk-src
7z x -o%{_builddir}/lzma-sdk-src %{SOURCE1}
mkdir %{_builddir}/lzma-sdk-src/C/7z
find "%{_builddir}/lzma-sdk-src/C" -maxdepth 1 -type f \
     \( -name '*.c' -o -name '*.h' -o -name '*.rc' \) \
     -exec mv {} "%{_builddir}/lzma-sdk-src/C/7z/" \;

%build
%cmake -DWINUAE_LZMA_SDK_SOURCE_DIR=%{_builddir}/lzma-sdk-src/C \
       -DWINUAE_UNIX_WITH_PPC_QEMU=OFF \
       -DWINUAE_UNIX_BUNDLE_DRIVE_SOUNDS=OFF \
       -DWINUAE_UNIX_WITH_FLOPPYBRIDGE=OFF \
       -DWINUAE_UNIX_BUILD_FLOPPYBRIDGE_PLUGIN=OFF
%cmake_build

%install
%cmake_install
install -p -m 755 %{_builddir}/%{name}-%{version}/build/winuae %{buildroot}%{_bindir}/winuae
%fdupes %{_datadir}/winuae

%files
%defattr(-,root,root,-)
%doc README.md README_unix.md
%{_bindir}/winuae
%{_datadir}/applications/net.winuae.WinUAE.desktop
%{_datadir}/icons/hicolor/256x256/apps/winuae.png
%{_datadir}/icons/hicolor/256x256/mimetypes/application-x-winuae-config.png
%{_datadir}/metainfo/net.winuae.WinUAE.metainfo.xml
%{_datadir}/mime/packages/net.winuae.WinUAE.xml
%{_datadir}/winuae

%changelog
