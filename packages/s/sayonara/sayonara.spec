#
# spec file for package sayonara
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


%define tag     stable1
Name:           sayonara
Version:        1.12.0
Release:        0
Summary:        A lightweight Qt Audio player
License:        GPL-3.0-or-later
Group:          Productivity/Multimedia/Sound/Players
URL:            https://sayonara-player.com
Source:         https://gitlab.com/luciocarreras/%{name}-player/-/archive/%{version}-%{tag}/%{name}-player-%{version}-%{tag}.tar.gz
Source99:       %{name}-rpmlintrc
# PATCH-FIX-OPENSUSE sayonara-test-pad-use-after-free.patch -- test reads the refcount of an already freed GstPad, fails randomly
Patch0:         sayonara-test-pad-use-after-free.patch
# PATCH-FIX-OPENSUSE sayonara-test-playlist-timeout.patch -- 5 ms timeout is too short on busy workers, fails randomly
Patch1:         sayonara-test-playlist-timeout.patch
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
# BroadcastTest needs audioconvert, audioresample and lamemp3enc
BuildRequires:  gstreamer-plugins-base
BuildRequires:  gstreamer-plugins-good
BuildRequires:  pkgconfig
BuildRequires:  cmake(Qt5LinguistTools)
BuildRequires:  pkgconfig(Qt5Core) >= 5.8
BuildRequires:  pkgconfig(Qt5DBus)
BuildRequires:  pkgconfig(Qt5Network)
BuildRequires:  pkgconfig(Qt5Sql)
BuildRequires:  pkgconfig(Qt5Svg)
BuildRequires:  pkgconfig(Qt5Test)
BuildRequires:  pkgconfig(Qt5Widgets)
BuildRequires:  pkgconfig(Qt5Xml)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gstreamer-1.0)
BuildRequires:  pkgconfig(gstreamer-app-1.0)
BuildRequires:  pkgconfig(gstreamer-audio-1.0)
BuildRequires:  pkgconfig(gstreamer-base-1.0)
BuildRequires:  pkgconfig(taglib)
BuildRequires:  pkgconfig(zlib)
# needed by the Qt5 Sql SQLite driver at runtime and in tests
BuildRequires:  libQt5Sql5-sqlite
Requires:       libQt5Sql5-sqlite
Recommends:     %{name}-lang
Recommends:     gstreamer-plugins-bad
Recommends:     gstreamer-plugins-good
Recommends:     gstreamer-plugins-libav
Recommends:     gstreamer-plugins-ugly
# sayonara-ctl and sayonara-query
Recommends:     python3-dbus-python

%description
Small and lightweight music player.

Main features:
 * Many supported music and playlist formats
 * Media library with search function
 * Directory view
 * External device support
 * Genre organization
 * Playlist view organized by tabs
 * Dynamic playback

%lang_package

%prep
%autosetup -p1 -n %{name}-player-%{version}-%{tag}
sed -i '1s|^#!%{_bindir}/env python3|#!%{_bindir}/python3|' src/DBus/sayonara-ctl src/DBus/sayonara-query

%build
%cmake \
  -DWITH_TESTS=ON \
  -DENABLE_PCH=OFF
%cmake_build

%install
%cmake_install
%fdupes %{buildroot}%{_datadir}

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%files
%license LICENSE
%doc MANUAL README.md
%{_bindir}/sayonara
%{_bindir}/sayonara-ctl
%{_bindir}/sayonara-query
%{_datadir}/metainfo/com.sayonara-player.Sayonara.appdata.xml
%{_datadir}/applications/com.sayonara-player.Sayonara.desktop
%{_datadir}/icons/hicolor/*/apps/sayonara.*
%{_mandir}/man1/sayonara.1%{?ext_man}
%{_mandir}/man1/sayonara-ctl.1%{?ext_man}
%{_mandir}/man1/sayonara-query.1%{?ext_man}
%dir %{_datadir}/sayonara
%exclude %{_datadir}/sayonara/translations

%files lang
%{_datadir}/sayonara/translations/

%changelog
