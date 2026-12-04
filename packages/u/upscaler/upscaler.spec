#
# spec file for package upscaler
#
# Copyright (c) 2026 SUSE LLC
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


%define appid io.gitlab.theevilskeleton.Upscaler
Name:           upscaler
Version:        1.6.5
Release:        0
Summary:        Upscale and enhance images
License:        CC-BY-SA-4.0 AND GPL-3.0-only
URL:            https://gitlab.gnome.org/World/Upscaler
Source:         %{url}/-/archive/%{version}/Upscaler-%{version}.tar.bz2
BuildRequires:  AppStream
BuildRequires:  blueprint-compiler
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gettext
BuildRequires:  glib2-tools
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  python3
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gtk4) >= 4.16
BuildRequires:  pkgconfig(libadwaita-1) >= 1.8
Requires:       libadwaita-1-0 >= 1.8
Requires:       python3-Pillow
Requires:       python3-gobject
Requires:       python3-vulkan
Requires:       typelib(Adw)
Requires:       typelib(Gtk)
Requires:       upscayl-ncnn
BuildArch:      noarch

%description
Upscaler is a GTK4 + libadwaita application that upscales and enhances
images. It is a graphical front-end for the Real-ESRGAN ncnn Vulkan
engine.

%lang_package

%prep
%autosetup -p1 -n Upscaler-%{version}

%build
%meson -Dnetwork_tests=false
%meson_build

%install
%meson_install
%find_lang %{name}
%fdupes %{buildroot}%{_datadir}

%check
%meson_test

%files
%license COPYING
%doc PRESS.md README.md
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/glib-2.0/schemas/%{appid}.gschema.xml
%{_datadir}/icons/hicolor/*/apps/%{appid}*.svg
%{_datadir}/metainfo/%{appid}.metainfo.xml

%files lang -f %{name}.lang

%changelog
