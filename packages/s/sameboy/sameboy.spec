#
# spec file for package sameboy
#
# Copyright (c) 2025 SUSE LLC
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


Name:           sameboy
Version:        1.0.2
Release:        0
Summary:        Game Boy and Game Boy Color emulator
License:        MIT
Group:          System/Emulators/Other
URL:            https://sameboy.github.io/
Source:         https://github.com/LIJI32/SameBoy/archive/refs/tags/v%{version}.tar.gz#/SameBoy-%{version}.tar.gz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  rgbds
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)

%description
SameBoy is an open source Game Boy (DMG) and Game Boy Color (CGB) emulator,
written in portable C. It has an SDL frontend and a libretro core.
It also includes a text-based debugger with an expression evaluator.

https://sameboy.github.io/

%prep
%autosetup -p1 -n SameBoy-%{version}

%build
%make_build \
    xdg-thumbnailer sdl \
    DATA_DIR=%{_datadir}/%{name}/

%install
mkdir -p %{buildroot}/%{_bindir} \
         %{buildroot}/%{_datadir}

%make_install \
    PREFIX=%{_prefix} \
    DATA_DIR=%{_datadir}/%{name}/ \
    FREEDESKTOP=true \
    CONF=release

%files
%license LICENSE
%{_bindir}/%{name}
%{_bindir}/%{name}-thumbnailer
%{_datadir}/%{name}
%{_datadir}/thumbnailers
%{_datadir}/thumbnailers/%{name}.thumbnailer
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png
%{_datadir}/icons/hicolor/*/mimetypes/*-gameboy-*.png
%{_datadir}/mime/packages/sameboy.xml

%changelog
