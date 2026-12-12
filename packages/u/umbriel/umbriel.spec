#
# spec file for package umbriel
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


Name:           umbriel
Version:        1.0.0
Release:        0
Summary:        Wayland compositor with scrolling and dwindle layout
License:        MIT
URL:            https://github.com/noctalia-dev/umbriel
Source0:        %{name}-%{version}.tar.gz
Patch0:         umbriel-ranges-to.patch
Patch1:         umbriel-print-compat.patch
BuildRequires:  meson
BuildRequires:  gcc-c++
BuildRequires:  glibc-devel
BuildRequires:  pkgconfig(wlroots-0.20) >= 0.20.1
BuildRequires:  pkgconfig(wayland-server) >= 1.24
BuildRequires:  pkgconfig(wayland-protocols) >= 1.47
BuildRequires:  pkgconfig(xkbcommon) >= 1.10.0
BuildRequires:  pkgconfig(libinput) >= 1.29
BuildRequires:  pkgconfig(libeis-1.0) >= 1.3
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libsystemd) >= 243
BuildRequires:  pkgconfig(pixman-1) >= 0.43
BuildRequires:  pkgconfig(libdrm) >= 2.4.129
BuildRequires:  pkgconfig(libdisplay-info) >= 0.3
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(tomlplusplus)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xcb-icccm)
BuildRequires:  pkgconfig(xcb-ewmh)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(jemalloc)
Requires:       adwaita-fonts
Requires:       xdg-desktop-portal-umbriel
Recommends:     (kitty or alacritty or foot)
Recommends:     (nautilus or nemo)
Recommends:     google-noto-fonts
Recommends:     noctalia
Recommends:     xdg-desktop-portal-gnome
Conflicts:      umbriel-git

%description
Umbriel is a Wayland compositor designed for daily use, with scrolling and dwindle layouts, per-output workspaces, window rules, blur, shadows, and fluid animations

It runs independently and can be paired with Noctalia, which provides a first-class desktop shell experience for Umbriel. Umbriel is built in C++23 on wlroots and SceneFX, with Xwayland support provided by xwayland-satellite and portal screen capture and sharing by xdg-desktop-portal-umbriel, an xdg-desktop-portal backend for Umbriel

%prep
%autosetup -p1

%build
%meson -Db_lto=true -Dtests=disabled
%meson_build

%check
%meson_test

%install
%meson_install
# dinit is unneeded on a systemd system
rm -f %{buildroot}%{_prefix}/lib/dinit.d/user/%{name} \
      %{buildroot}%{_prefix}/lib/dinit.d/user/%{name}-session

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_bindir}/start-%{name}
%{_datadir}/%{name}
%{_datadir}/wayland-sessions
%{_datadir}/wayland-sessions/%{name}.desktop
%{_prefix}/lib/systemd/user/%{name}.service
%{_prefix}/lib/systemd/user/%{name}-session.target
%{_prefix}/lib/systemd/user/%{name}-shutdown.target

%changelog
