#
# spec file for package abbaye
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


Name:           abbaye
Version:        2.0.5
Release:        0
Summary:        Abbaye des Morts
License:        GPL-3.0-only AND CC-BY-3.0
Group:          Amusements/Games/Action/Arcade
URL:            https://locomalito.com/abbaye_des_morts.php
Source0:        https://github.com/nevat/abbayedesmorts-gpl/archive/v%{version}.tar.gz#/%{name}desmorts-gpl-%{version}.tar.gz
BuildRequires:  gcc
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(SDL2_image)
BuildRequires:  pkgconfig(SDL2_mixer)
BuildRequires:  pkgconfig(sdl2)

%description
A style close to Spectrum ZX, with its dark background and bright colors,
proper fit with the story, because it does look old and somewhat horrifying.
Also, the gameplay is direclty inspired by Manic Miner and Jet Set Willy.

%prep
%autosetup -n abbayedesmorts-gpl-%{version} -p1

%build
%make_build

%install
%make_install

# Move appstream to the current standard location
mkdir -p %{buildroot}/%{_datadir}/metainfo
mv %{buildroot}/%{_datadir}/appdata/%{name}.appdata.xml %{buildroot}/%{_datadir}/metainfo

%files
%{_bindir}/abbayev2
%{_datadir}/abbayev2
%{_datadir}/applications/%{name}.desktop
%{_datadir}/metainfo/%{name}.appdata.xml
%{_datadir}/pixmaps/%{name}.png

%changelog
