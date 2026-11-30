#
# spec file for package namaz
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

%define appid io.github.ikhlasulov.Namaz
Name:           namaz
Version:        1.1.13
Release:        0
Summary:        Muslim prayer times, Qibla direction and Hijri calendar
# Legal-Review-Notice: the Rust core statically links symphonia (MPL-2.0) and
# embeds the tzf-dist timezone boundaries (ODbL-1.0).  The vendored sources in
# this source RPM satisfy MPL-2.0 section 3.2; the ODbL attribution text is
# shipped as a license file.  The bundled audio recordings carry no stated
# licence (see assets/audio/audio.LICENSE).
License:        GPL-3.0-or-later AND CC0-1.0 AND CC-BY-4.0 AND MPL-2.0 AND ODbL-1.0
URL:            https://github.com/ikhlasulov/namaz
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
# PATCH-FIX-OPENSUSE namaz-arch-update-test.patch -- skip the update asset test on architectures for which upstream publishes no release assets
Patch0:         %{name}-arch-update-test.patch
BuildRequires:  appstream-glib
BuildRequires:  cargo
BuildRequires:  cmake >= 3.21
# The Qt UI tests run on the offscreen platform and need at least one font;
# Qt's fallback metrics without any installed font break the layout tests.
BuildRequires:  dejavu-fonts
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
# hicolor-icon-theme owns the icon theme directories we install into, and
# provides them in the build root for the filelist check.  It is not a
# runtime dependency: the icon cache is handled by file triggers.
BuildRequires:  hicolor-icon-theme
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  zstd
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6PrintSupport)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  pkgconfig(alsa)

%description
Namaz is a free, native Linux application for the five daily prayers. It
calculates prayer times from your coordinates and chosen calculation method,
shows the Qibla direction and a Hijri calendar, and can play the adhan,
reminders and iqama from the system tray.

The interface follows the KDE Plasma human interface guidelines and integrates
with the desktop through XDG autostart, a D-Bus API, desktop notifications and
the KDE screen locker.

%prep
%autosetup -p1 -a1

# The Rust core is built by cargo from CMake; point it at the vendored crates.
mkdir -p .cargo
cat > .cargo/config.toml <<'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF

%build
# Upstream's Release profile sets strip = true; keep DWARF so that
# find-debuginfo can split it into the debuginfo package.
export CARGO_PROFILE_RELEASE_STRIP=none
%cmake_qt6 -S ui \
    -DCMAKE_BUILD_TYPE=Release \
    -DCMAKE_INSTALL_LIBDIR=%{_lib}/%{name} \
    -DNAMAZ_CARGO_OFFLINE=ON
%{qt6_build}

%install
%{qt6_install}

%check
export QT_QPA_PLATFORM=offscreen
cargo test --offline --release --workspace --target-dir build/cargo
%ctest
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/%{appid}.metainfo.xml

%files
%doc README.md CHANGELOG.md
%license LICENSE
%license vendor/tzf-dist/LICENSE_DATA
%{_bindir}/%{name}
%dir %{_libdir}/%{name}
%{_libdir}/%{name}/lib%{name}_core.so
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/metainfo/%{appid}.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/%{appid}.png
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/audio.LICENSE
%{_datadir}/%{name}/cities.LICENSE
%dir %{_datadir}/%{name}/wave
%{_datadir}/%{name}/wave/*.ogg

%changelog
