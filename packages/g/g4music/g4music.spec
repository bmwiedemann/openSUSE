#
# spec file for package g4music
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


%global commit 36f55b7395df4c27dc195a275248f70373869367
Name:           g4music
Version:        4.6.2
Release:        0
Summary:        Fast GTK 4 music player with an adaptive interface
License:        GPL-3.0-or-later AND GPL-2.0-or-later AND CC0-1.0
URL:            https://gitlab.gnome.org/neithern/g4music
Source0:        %{url}/-/archive/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:  AppStream
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  glib2-tools
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-tag-1.0)
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(libadwaita-1)
BuildRequires:  pkgconfig(vapigen)
BuildRequires:  pkgconfig(vapigen-0.56)
Requires:       dbus-1-common
Requires:       hicolor-icon-theme

%description
G4Music is a fast and lightweight GTK 4 music player with an adaptive user
interface. It supports large music collections, gapless playback, ReplayGain,
and MPRIS control.

%prep
%autosetup -n %{name}-v%{version}-%{commit}

%build
%meson --buildtype=release
%meson_build

%install
%meson_install
%find_lang %{name}

%check
%meson_test

%files -f %{name}.lang
%doc README.md
%license COPYING
%{_bindir}/g4music
%{_datadir}/applications/com.github.neithern.g4music.desktop
%{_datadir}/dbus-1/services/com.github.neithern.g4music.service
%{_datadir}/glib-2.0/schemas/com.github.neithern.g4music.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/com.github.neithern.g4music.svg
%{_datadir}/icons/hicolor/symbolic/apps/com.github.neithern.g4music-symbolic.svg
%{_datadir}/metainfo/com.github.neithern.g4music.metainfo.xml

%changelog
