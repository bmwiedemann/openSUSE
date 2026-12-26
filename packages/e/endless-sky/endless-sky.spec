#
# spec file for package endless-sky
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%define lname   io.github.endless_sky.endless_sky
Name:           endless-sky
Version:        0.11.4
Release:        0
Summary:        Space exploration, trading, and combat game
License:        GPL-3.0-or-later AND CC-BY-3.0 AND CC-BY-4.0 AND CC-BY-SA-3.0 AND CC-BY-SA-4.0 AND CC0-1.0 AND SUSE-Public-Domain
Group:          Amusements/Games/Action/Arcade
URL:            https://endless-sky.github.io/
Source0:        https://github.com/%{name}/%{name}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# PATCH-FIX-OPENSUSE endless-sky-fix-data-path.patch -- Fix installation path of data
Patch0:         endless-sky-fix-data-path.patch
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  Catch2-devel
BuildRequires:  cmake
BuildRequires:  hicolor-icon-theme
BuildRequires:  libjpeg8-devel
BuildRequires:  libmad-devel
BuildRequires:  libuuid-devel
BuildRequires:  minizip-devel
BuildRequires:  mold
BuildRequires:  pkgconfig
BuildRequires:  xdg-utils
BuildRequires:  pkgconfig(flac++)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glew)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(libavif)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(mad)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(sdl2)

%description
Explore other star systems. Earn money by trading, carrying passengers,
or completing missions. Use your earnings to buy a better ship or to
upgrade the weapons and engines on your current one. Blow up pirates.
Take sides in a civil war. Or leave human space behind and hope to
find some friendly aliens whose culture is more civilized than your own...

%prep
%autosetup -p1

%build
CXXFLAGS="%{optflags} -fvisibility=hidden -fvisibility-inlines-hidden -Wno-error=dangling-reference -fuse-ld=mold"
CFLAGS="%{optflags} -fvisibility=hidden -fuse-ld=mold"
%cmake -LA \
    -DCMAKE_INSTALL_PREFIX="/usr/" \
    -DCMAKE_C_FLAGS="$CFLAGS" \
    -DCMAKE_CXX_FLAGS="$CXXFLAGS" \
    -DCMAKE_BUILD_TYPE="Release"
%cmake_build

%install
%cmake_install
%fdupes %{buildroot}

%check
%ctest --label-regex '^unit$'

%files
%license license.txt
%doc README.md changelog copyright
%{_bindir}/%{name}
%{_datadir}/%{name}/
%{_datadir}/icons/hicolor/*/apps/%{name}.png
%{_datadir}/applications/%{lname}.desktop
%{_mandir}/man6/*
%dir %{_datadir}/metainfo
%{_datadir}/metainfo/%{lname}.appdata.xml

%changelog
