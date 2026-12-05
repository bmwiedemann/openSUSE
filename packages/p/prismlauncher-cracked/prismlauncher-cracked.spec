#
# spec file for package prismlauncher-cracked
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


%define __builder ninja
%define _name PrismLauncher
Name:           prismlauncher-cracked
Version:        12.0.0
Release:        0
Summary:        A custom launcher for Minecraft
License:        GPL-3.0-only AND Apache-2.0 AND LGPL-3.0-only AND OFL-1.1 AND LGPL-2.1-only AND MIT AND BSD-3-Clause
URL:            https://github.com/Diegiwg/%{_name}-Cracked
Source0:        https://github.com/Diegiwg/%{_name}-Cracked/releases/download/%{version}/%{_name}-%{version}.tar.gz
BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  java-17-devel
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  cmake(Qt6Concurrent)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6CoreTools)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6NetworkAuth)
BuildRequires:  cmake(Qt6OpenGL)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(Qt6Xml)
BuildRequires:  cmake(cmark)
BuildRequires:  cmake(tomlplusplus)
BuildRequires:  pkgconfig(gamemode)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(libqrencode)
BuildRequires:  pkgconfig(scdoc)
BuildRequires:  pkgconfig(zlib)
# libQt6Svg6 needed to render SVG icons in the resource provider dialogs.
Requires:       libQt6Svg6
Requires:       pciutils
# qt6-imageformats needed to render WEBP icons in the resource provider dialogs.
Requires:       qt6-imageformats
Recommends:     (java-25 or java-21 or java-17 or java-1.8.0 or java-1.7.0)
# xrandr needed for LWJGL on NVidia blob https://github.com/LWJGL/lwjgl/issues/128
Recommends:     xrandr
Suggests:       flite
Suggests:       gamemode
Conflicts:      prismlauncher
ExcludeArch:    i586 armv6hl armv7hl ppc s390

%description
A custom launcher for Minecraft that allows you to easily manage multiple installations of Minecraft at once
with unblocked the use of Offline Accounts, disabling the restriction of having a functional Online Account.

%prep
%autosetup -p1 -n %{_name}-%{version}
sed -i -e 's|\$ORIGIN/||' -e 's/\${TODAY}/unknown/' CMakeLists.txt
# https://github.com/PrismLauncher/PrismLauncher?tab=readme-ov-file#forkingredistributingcustom-builds-policy
sed -i -e '/Launcher_MSA_CLIENT_ID/d' -e '/Launcher_CURSEFORGE_API_KEY/d' CMakeLists.txt

%build
export CMAKE_GENERATOR="Ninja"
%cmake -LA \
       -DLauncher_BUILD_PLATFORM="openSUSE" \
       -DLauncher_QT_VERSION_MAJOR="6"
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%license COPYING.md LICENSE
%doc README.md
%{_bindir}/prismlauncher
%dir %{_datadir}/%{_name}
%{_datadir}/%{_name}/*
%{_datadir}/applications/org.prismlauncher.%{_name}.desktop
%{_datadir}/icons/hicolor/*/apps/org.prismlauncher.%{_name}.{png,svg}
%dir %{_datadir}/metainfo
%{_datadir}/metainfo/org.prismlauncher.%{_name}.metainfo.xml
%{_datadir}/mime/packages/org.prismlauncher.%{_name}.xml
%dir %{_datadir}/qlogging-categories6
%{_datadir}/qlogging-categories6/prismlauncher.categories
%{_mandir}/man?/prismlauncher.*

%changelog
