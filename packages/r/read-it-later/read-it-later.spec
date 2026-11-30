#
# spec file for package read-it-later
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

%define         _lto_cflags %{nil}
Name:           read-it-later
Version:        0.6.3
Release:        0
Summary:        A Wallabag client built with GTK
License:        CC0-1.0 AND GPL-3.0-or-later
URL:            https://gitlab.gnome.org/World/read-it-later
Source0:        %{name}-%{version}.tar.xz
Source1:        vendor.tar.xz
# Source-Binary-Exception: vendor.tar.xz:vendor/wit-parser/tests/* -- test-data: upstream wit-parser test fixture, neither linked nor shipped
BuildRequires:  AppStream
BuildRequires:  cargo-packaging
BuildRequires:  desktop-file-utils
BuildRequires:  gettext-tools
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.92
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gio-2.0) >= 2.88
BuildRequires:  pkgconfig(glib-2.0) >= 2.88
BuildRequires:  pkgconfig(gtk4) >= 4.21
BuildRequires:  pkgconfig(libadwaita-1) >= 1.9
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(webkitgtk-6.0) >= 2.40
BuildRequires:  pkgconfig(zlib)
ExclusiveArch:  %{rust_tier1_arches}

%description
Read It Later is a Wallabag client built with GTK 4 for the GNOME
desktop. It lets you save web articles and read them later, either
offline or synced with your Wallabag instance.

%lang_package

%prep
%autosetup -p1 -a1

%build
export RUSTFLAGS="%{build_rustflags}"
%meson
%meson_build

%install
export RUSTFLAGS="%{build_rustflags}"
%meson_install
%find_lang %{name} %{?no_lang_C}

%check
%meson_test

%files
%license LICENSE.md
%doc README.md
%{_bindir}/%{name}
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/resources.gresource
%{_datadir}/applications/com.belmoussaoui.ReadItLater.desktop
%{_datadir}/dbus-1/services/com.belmoussaoui.ReadItLater.service
%{_datadir}/glib-2.0/schemas/com.belmoussaoui.ReadItLater.gschema.xml
%{_datadir}/icons/hicolor/scalable/apps/com.belmoussaoui.ReadItLater.svg
%{_datadir}/icons/hicolor/symbolic/apps/com.belmoussaoui.ReadItLater-symbolic.svg
%{_datadir}/metainfo/com.belmoussaoui.ReadItLater.metainfo.xml

%files lang -f %{name}.lang

%changelog
