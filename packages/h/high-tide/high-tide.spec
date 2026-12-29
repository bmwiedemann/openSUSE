#
# spec file for package high-tide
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


%define appid io.github.nokse22.high-tide
Name:           high-tide
Version:        1.21.0
Release:        0
Summary:        Libadwaita client for the TIDAL music streaming service
License:        GPL-3.0-or-later
URL:            https://github.com/Nokse22/high-tide
Source:         %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
BuildRequires:  AppStream
BuildRequires:  blueprint-compiler
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gettext
BuildRequires:  hicolor-icon-theme
BuildRequires:  meson >= 0.62.0
BuildRequires:  pkgconfig
BuildRequires:  python3-gobject
BuildRequires:  python3-pypresence
BuildRequires:  python3-requests
BuildRequires:  python3-tidalapi >= 0.9.0
# blueprint-compiler checks the UI files against these typelibs
BuildRequires:  typelib(Adw) = 1
BuildRequires:  typelib(Gtk) = 4.0
# the test suite encodes and converts FLAC files
BuildRequires:  gstreamer-plugins-base
BuildRequires:  gstreamer-plugins-good
# for the test suite, which imports the app modules
BuildRequires:  typelib(Gst) = 1.0
BuildRequires:  typelib(GstController) = 1.0
BuildRequires:  typelib(GstPbutils) = 1.0
BuildRequires:  typelib(Secret) = 1
BuildRequires:  typelib(Xdp) = 1.0
BuildRequires:  pkgconfig(gio-2.0)
Requires:       gstreamer-plugins-base
Requires:       gstreamer-plugins-good
Requires:       python3-gobject
Requires:       python3-pypresence
Requires:       python3-requests
Requires:       python3-segno
Requires:       python3-tidalapi >= 0.9.0
Requires:       typelib(Adw) = 1
Requires:       typelib(Graphene) = 1.0
Requires:       typelib(Gst) = 1.0
Requires:       typelib(GstController) = 1.0
Requires:       typelib(GstPbutils) = 1.0
Requires:       typelib(Gtk) = 4.0
Requires:       typelib(Secret) = 1
Requires:       typelib(Xdp) = 1.0
# AAC streams (low/high quality) need an AAC decoder
Recommends:     gstreamer-plugins-libav
# gtk4paintablesink, for moving album covers
Recommends:     gstreamer-plugins-rs
# JACK audio output option
Suggests:       gstreamer-plugins-good-jack
BuildArch:      noarch

%description
High Tide is an unofficial Libadwaita client for the TIDAL music
streaming service. It supports browsing and searching the catalogue,
playlists, mixes, lyrics, gapless playback, ReplayGain normalization,
MPRIS, Last.fm/ListenBrainz scrobbling and Discord Rich Presence.

A TIDAL subscription is needed to play music.

%lang_package

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install
# install_subdir('.') in src/meson.build also copies the build files
rm %{buildroot}%{_datadir}/%{name}/high_tide/meson.build \
   %{buildroot}%{_datadir}/%{name}/high_tide/high-tide.in
%find_lang %{name} %{?no_lang_C}
%fdupes %{buildroot}%{_datadir}

%check
%meson_test
# Upstream tests load the app from its install location; no window,
# network or real keyring is used (see tests/support.py).
# test_keyring is skipped: outside Flatpak the app always unlocks the
# keyring through a running Secret Service (org.freedesktop.secrets),
# which the build root does not have
export HIGH_TIDE_PACKAGE=%{buildroot}%{_datadir}/%{name}
# test_music_folder needs the app's compiled GSettings schema; meson does
# not compile it when installing with DESTDIR
mkdir test-schemas
glib-compile-schemas --strict --targetdir=test-schemas \
    %{buildroot}%{_datadir}/glib-2.0/schemas
export GSETTINGS_SCHEMA_DIR=$PWD/test-schemas GSETTINGS_BACKEND=memory
pushd tests
python3 -m unittest -v $(ls test_*.py | grep -v '^test_keyring.py$' | sed 's/\.py$//')
popd
appstreamcli validate --no-net %{buildroot}%{_datadir}/appdata/%{appid}.appdata.xml

%files
%license COPYING
%doc README.md
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/appdata/%{appid}.appdata.xml
%{_datadir}/glib-2.0/schemas/%{appid}.gschema.xml
%{_datadir}/icons/hicolor/*/apps/%{appid}*.svg

%files lang -f %{name}.lang

%changelog
