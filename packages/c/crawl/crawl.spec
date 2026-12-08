#
# spec file for package crawl
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2011 Sascha Peilicke <sasch.pe@gmx.de>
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

# avoid contentions between SDL vector and gcc defines
# see:  https://github.com/crawl/crawl/issues/386
%ifarch ppc64le
%define tmpflags %{optflags} -std=gnu++11
%else
%define tmpflags %{optflags}
%endif

%define about Crawl is a fun game in the grand tradition of games like Rogue, Hack, and Moria.\
Your objective is to travel deep into a subterranean cave complex and retrieve the Orb of Zot, \
which is guarded by many horrible and hideous creatures.
Name:           crawl
Version:        0.34.1
Release:        0
Summary:        Roguelike dungeon exploration game
License:        GPL-2.0-or-later
Group:          Amusements/Games/RPG
URL:            https://crawl.develz.org/
Source:         https://github.com/crawl/crawl/releases/download/%{version}/stone_soup-%{version}-nodeps.tar.xz
BuildRequires:  dejavu-fonts
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  git-core
BuildRequires:  hicolor-icon-theme
BuildRequires:  libpng-devel
BuildRequires:  lua54-devel
BuildRequires:  ncurses-devel
BuildRequires:  pkgconfig
BuildRequires:  pngcrush
BuildRequires:  python3
BuildRequires:  python3-PyYAML
BuildRequires:  pkgconfig(SDL2_image)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(sqlite3)
Requires:       %{name}-data = %{version}

%description
%{about}

This is the Stone Soup version of Dungeon Crawl.

%package sdl
Summary:        Roguelike dungeon exploration game (SDL version)
Group:          Amusements/Games/RPG
Requires:       %{name}-data = %{version}
Provides:       %{name} = %{version}

%description sdl
%{about}

This is the (SDL-based) tiled Stone Soup version of Dungeon Crawl.

%package data
Summary:        Roguelike dungeon exploration game (Data files)
Group:          Amusements/Games/RPG
Requires:       %{name} = %{version}
BuildArch:      noarch

%description data
These are the data files for Dungeon Crawl Stone Soup.

%prep
%autosetup -p1 -n stone_soup-%{version}
cd ..
cp -a stone_soup-%{version} stone_soup-%{version}-ncurses

%build
cd source
# sdl build
%make_build \
    CFOPTIMIZE= \
    EXTERNAL_FLAGS="%{tmpflags}" \
    EXTERNAL_LDFLAGS="%{build_ldflags}" \
    INSTALL_UGRP=root:root \
    NO_TRY_GOLD=1 \
    NO_TRY_LLD=1 \
    BINDIR=%{_bindir} \
    DATADIR=%{_datadir}/%{name} \
    bin_prefix=bin \
    prefix=%{_prefix} \
    TILES=1 \
    GAME=crawl-sdl \
    all \
    %{?_smp_mflags}

# ncurses build
cd ../../stone_soup-%{version}-ncurses/source
%make_build \
    CFOPTIMIZE= \
    EXTERNAL_FLAGS="%{tmpflags}" \
    EXTERNAL_LDFLAGS="%{build_ldflags}" \
    INSTALL_UGRP=root:root \
    NO_TRY_GOLD=1 \
    NO_TRY_LLD=1 \
    BINDIR=%{_bindir} \
    DATADIR=%{_datadir}/%{name} \
    bin_prefix=bin \
    prefix=%{_prefix} \
    all \
    %{?_smp_mflags}

%install
cd source
# make install wants the exact same flags as build (including jobs [-j4])
# else it will trigger a rebuild
%make_install \
    CFOPTIMIZE= \
    EXTERNAL_FLAGS="%{tmpflags}" \
    EXTERNAL_LDFLAGS="%{build_ldflags}" \
    INSTALL_UGRP=root:root \
    NO_TRY_GOLD=1 \
    NO_TRY_LLD=1 \
    BINDIR=%{_bindir} \
    DATADIR=%{_datadir}/%{name} \
    bin_prefix=bin \
    prefix=%{_prefix} \
    TILES=1 \
    GAME=crawl-sdl \
    install-xdg-data \
    %{?_smp_mflags}

install -D -m0644 ../docs/%{name}.6 %{buildroot}%{_mandir}/man6/%{name}.6
install -D -m0755 ../../stone_soup-%{version}-ncurses/source/crawl %{buildroot}%{_bindir}/crawl
%fdupes %{buildroot}%{_datadir}/%{name}

%files sdl
%attr(0755,root,root) %{_bindir}/%{name}-sdl
%{_datadir}/applications/org.develz.Crawl_tiles.*
%{_datadir}/icons/hicolor/*/apps/org.develz.Crawl_tiles.*
%{_datadir}/metainfo/org.develz.Crawl_tiles.*

%files data
%{_datadir}/%{name}

%files
%license LICENSE
%attr(0755,root,root) %{_bindir}/%{name}
%{_mandir}/man6/*

%changelog
