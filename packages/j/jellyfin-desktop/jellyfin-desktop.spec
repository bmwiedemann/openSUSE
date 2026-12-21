#
# spec file for package jellyfin-desktop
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


%define qt6_version 6.0.0
Name:           jellyfin-desktop
Version:        2.0.0
Release:        0
Summary:        Jellyfin desktop client
License:        GPL-2.0-only
URL:            https://github.com/jellyfin/jellyfin-desktop
Source0:        https://github.com/jellyfin/jellyfin-desktop/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# PATCH-FIX-UPSTREAM mpvqt-1.2.0-compat.patch gh#jellyfin/jellyfin-desktop@0d1493483958c2f00af4975c531b0ab1da75ad42 -- Fix build with mpvqt 1.2.0
Patch0:         mpvqt-1.2.0-compat.patch
BuildRequires:  cmake >= 3.10
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  cmake(MpvQt)
BuildRequires:  cmake(Qt6Core) >= %{qt6_version}
BuildRequires:  cmake(Qt6DBus) >= %{qt6_version}
BuildRequires:  cmake(Qt6Gui) >= %{qt6_version}
BuildRequires:  cmake(Qt6Network) >= %{qt6_version}
BuildRequires:  cmake(Qt6OpenGL) >= %{qt6_version}
BuildRequires:  cmake(Qt6Qml) >= %{qt6_version}
BuildRequires:  cmake(Qt6Quick) >= %{qt6_version}
BuildRequires:  cmake(Qt6Test) >= %{qt6_version}
BuildRequires:  cmake(Qt6WebChannel) >= %{qt6_version}
BuildRequires:  cmake(Qt6WebEngineCore) >= %{qt6_version}
BuildRequires:  cmake(Qt6WebEngineQuick) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
BuildRequires:  cmake(Qt6Xml) >= %{qt6_version}
BuildRequires:  pkgconfig(libcec) >= 2.0
BuildRequires:  pkgconfig(mpv)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xrandr)
Requires:       qt6-declarative-imports
Requires:       qt6-webchannel-imports
Requires:       qt6-webengine-imports

%description
Jellyfin Desktop is a Jellyfin desktop client built with Qt WebEngine and
libmpv. It supports audio passthrough, hardware decoding, and playback of
more formats without transcoding.

%prep
%autosetup -p1

%build
%cmake -DCHECK_FOR_UPDATES=OFF -DCMAKE_SKIP_INSTALL_RPATH=ON
%cmake_build

%install
%cmake_install
%fdupes %{buildroot}%{_datadir}

%check
%ctest
desktop-file-validate %{buildroot}%{_datadir}/applications/org.jellyfin.JellyfinDesktop.desktop

%files
%license LICENSE
%doc README.md
%{_bindir}/jellyfin-desktop
%{_datadir}/applications/org.jellyfin.JellyfinDesktop.desktop
%{_datadir}/icons/hicolor/scalable/apps/org.jellyfin.JellyfinDesktop.svg
%{_datadir}/metainfo/org.jellyfin.JellyfinDesktop.appdata.xml

%changelog
