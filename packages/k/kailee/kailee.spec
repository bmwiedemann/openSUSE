#
# spec file for package kailee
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


Name:           kailee
Version:        0.9.2
Release:        0
Summary:        Minimal GTK4 DAW written in Rust
# Legal-Review-Notice: Symphonia audio codec crates linked into kailee are
# MPL-2.0; their sources ship in vendor.tar.zst.
License:        GPL-3.0-or-later AND MPL-2.0
URL:            https://kailee-daw.com
Source0:        %{name}-%{version}.tar.xz
Source1:        vendor.tar.zst
# Source-Binary-Exception: vendor.tar.zst:vendor/vcpkg*/test-data/* -- test-data: upstream vcpkg test fixtures, neither linked nor shipped
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading*/tests/* -- test-data: upstream libloading test fixtures, neither linked nor shipped
# Source-Binary-Exception: vendor.tar.zst:vendor/system-deps*/src/tests/* -- test-data: upstream system-deps test fixtures, neither linked nor shipped
BuildRequires:  cargo >= 1.92
BuildRequires:  cargo-packaging
BuildRequires:  clang-devel
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.92
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(gtk4) >= 4.18
BuildRequires:  pkgconfig(libadwaita-1) >= 1.7
BuildRequires:  pkgconfig(libpipewire-0.3)
Requires:       fluid-soundfont-gm
# Kailee opens these itself at runtime, so rpm can't find them by linking.
Requires:       libX11-6
Requires:       liblilv-0-0
Requires:       libsndfile1
Recommends:     libGLU.so.1()(64bit)
Recommends:     libICE.so.6()(64bit)
Recommends:     libOpenGL.so.0()(64bit)
Recommends:     libSM.so.6()(64bit)
# This is the unique complete set of deps to support any plugin
# from the linux plugdex. Optional because turning off plugins
# entirely is a valid usecase, then these become needless.
Recommends:     libatomic.so.1()(64bit)
Recommends:     libfftw3.so.3()(64bit)
Recommends:     libfftw3f.so.3()(64bit)
Recommends:     libfluidsynth.so.3()(64bit)
Recommends:     libjack.so.0()(64bit)
Recommends:     libsamplerate.so.0()(64bit)
Recommends:     libudisks2.so.0()(64bit)
Recommends:     libxcb-cursor.so.0()(64bit)
Recommends:     libxcb-dri2.so.0()(64bit)
Recommends:     libxcb-icccm.so.4()(64bit)
Recommends:     libxcb-util.so.1()(64bit)
Recommends:     libxcb-xkb.so.1()(64bit)
Recommends:     libxkbcommon-x11.so.0()(64bit)
Recommends:     libyaml-cpp.so.0.8()(64bit)
# Plugin editor windows are X11, so on Wayland they need XWayland.
Recommends:     xwayland
ExclusiveArch:  %{rust_tier1_arches}

%description
Minimal digital audio workstation built with GTK4 and written in Rust.
Record, edit and mix audio and MIDI with free and open source effect
and instrument plugins.

%prep
%autosetup -p1 -a1

%build
%{cargo_build}

%install
%{cargo_install}
install -Dm644 packaging/com.kailee_daw.Kailee.desktop \
    %{buildroot}%{_datadir}/applications/com.kailee_daw.Kailee.desktop
install -Dm644 packaging/com.kailee_daw.Kailee.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/com.kailee_daw.Kailee.metainfo.xml
install -Dm644 packaging/com.kailee_daw.Kailee.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/com.kailee_daw.Kailee.svg

%files
%license LICENSE licenses/mika-micro.md
%{_bindir}/kailee
%{_datadir}/applications/com.kailee_daw.Kailee.desktop
%{_datadir}/metainfo/com.kailee_daw.Kailee.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/com.kailee_daw.Kailee.svg

%changelog
