#
# spec file for package headless-gaming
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
%{!?hg_version:%global hg_version 1.0.0}

Name:           headless-gaming
Version:        %{hg_version}
Release:        1%{?dist}
Summary:        Manager for an isolated headless gaming session
License:        MIT
URL:            https://github.com/Jonatas-Goncalves/Headless-Gaming
Source0:        Headless-Gaming-%{hg_version}.tar.xz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(gtk4) >= 4.10
BuildRequires:  pkgconfig(glib-2.0) >= 2.66
BuildRequires:  gettext-tools
Requires:       libgtk-4-1 >= 4.10
Requires:       libglib-2_0-0 >= 2.66
Recommends:     sway
Recommends:     sunshine
Recommends:     pipewire
Recommends:     pipewire-pulseaudio
Recommends:     xdg-desktop-portal-wlr
Recommends:     moonlight

%description
Headless Gaming is a GTK4 desktop application that prepares, starts and
stops an isolated headless gaming session built on Sway and Sunshine.

The graphical interface runs on the host desktop and generates hardened
systemd user units (a target, a resource slice and two services). CPU affinity
and memory limits are applied through the slice, while Sway renders to a
headless Wayland backend and Sunshine streams the session to Moonlight
clients. Multiple profiles, GPU and audio isolation, input passthrough and
autostart modes are supported.

%prep
%setup -q -n Headless-Gaming-%{hg_version}

%build
%make_build PREFIX=%{_prefix}

%install
%make_install PREFIX=%{_prefix}

%find_lang %{name}

%files -f %{name}.lang
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/metainfo/dev.headlessgaming.HeadlessGaming.metainfo.xml
%{_datadir}/icons/hicolor/48x48/apps/%{name}.png
%{_datadir}/icons/hicolor/128x128/apps/%{name}.png
%{_datadir}/icons/hicolor/256x256/apps/%{name}.png
%{_datadir}/icons/hicolor/512x512/apps/%{name}.png
%{_datadir}/icons/hicolor/1024x1024/apps/%{name}.png
%{_datadir}/icons/hicolor/scalable/apps/%{name}.svg
%dir %{_datadir}/headless-gaming
%{_datadir}/headless-gaming/Wallpaper.png
%{_datadir}/headless-gaming/Wallpaper.png
%{_prefix}/lib/udev/rules.d/99-zz-headless-gaming-input.rules

%post
if command -v udevadm >/dev/null 2>&1; then
  udevadm control --reload-rules || :
  udevadm trigger --subsystem-match=input || :
  udevadm trigger --subsystem-match=misc || :
fi

%postun
if [ "$1" -eq 0 ] && command -v udevadm >/dev/null 2>&1; then
  udevadm control --reload-rules || :
fi

%changelog
