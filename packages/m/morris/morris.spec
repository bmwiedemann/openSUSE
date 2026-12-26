#
# spec file for package morris
#
# Copyright (c) 2024 SUSE LLC
# Copyright (c) 2020, Martin Hauke <mardnh@gmx.de>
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


Name:           morris
Version:        0.4
Release:        0
Summary:        Nine men's morris game
License:        GPL-3.0-or-later
Group:          Amusements/Games/Strategy/Other
URL:            https://nine-mens-morris.net/
Source:         https://github.com/farindk/morris/releases/download/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:  cmake >= 3.16
BuildRequires:  gcc-c++
BuildRequires:  gettext-tools
BuildRequires:  glib2-tools
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gthread-2.0)
BuildRequires:  pkgconfig(gtk+-3.0)

%description
Morris is an implementation of the board game "Nine Men's Morris".
Other names for this game are: Mills, Merrills, Morris, or Mühle in
German.
This implementation of Nine Men's Morris supports not only the
standard game, but also several rule-variants and different board
layouts. You can play against the computer, or simply use the
program to present the board, but play against another human
opponent. The computer opponent learns from previous games and
tries not to make the same mistake twice.

Among others, the game plays the following variants:
  * Lasker variant (moves are also allowed in the set-phase)
  * the Möbius board (invented by Ingo Althöfer)
  * the Windmill board
  * Pentagon and Hexagon boards
  * Morabaraba
  * Six and Seven Men's Morris
  * Tapatan, Achi, Nine Holes

Furthermore, the game supports:
  * advanced AI controls to tweak AI playing style
  * giving hints for good moves
  * showing the principal variation
  * move takeback (undo and redo)
  * internationalization (English, German, Chinese)
  * many board and rule variations, as well as free customization
    of rules
  * configurable display

%prep
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install
%find_lang %{name}

%check
%ctest

%files -f %{name}.lang
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/%{name}
%{_datadir}/applications/net.nine_mens_morris.Morris.desktop
%{_datadir}/glib-2.0/schemas/net.nine-mens-morris.gschema.xml
%{_datadir}/icons/hicolor/48x48/apps/net.nine_mens_morris.Morris.png
%{_datadir}/icons/hicolor/scalable/apps/net.nine_mens_morris.Morris.svg
%{_datadir}/metainfo/net.nine_mens_morris.Morris.metainfo.xml
%{_mandir}/man6/%{name}.6%{?ext_man}

%changelog
