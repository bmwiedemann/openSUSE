#
# spec file for package sonora
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License).
#
# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

%global appid io.github.nolight132.sonora
Name:           sonora
Version:        0.55.2
Release:        0
Summary:        Native music streaming client
# Legal-Review-Notice: the tag covers the linked closure, not just the workspace:
# - GPL-3.0-only: kakasi 0.1.0 (declares "GPL-3.0", no "or later" grant).
# - MPL-2.0: the sonorahq Symphonia fork and option-ext.
# - OFL-1.1/CC-BY-4.0/CC-BY-SA-4.0: fonts and icons embedded in the binary.
# - self_cell is dual Apache-2.0 OR GPL-2.0-only; the build relies on Apache-2.0.
License:        GPL-3.0-or-later AND GPL-3.0-only AND MPL-2.0 AND (Apache-2.0 OR MIT) AND MIT AND Apache-2.0 AND Unicode-3.0 AND BSD-3-Clause AND (MIT OR Unlicense) AND (Apache-2.0 OR MIT OR Zlib) AND ISC AND (Apache-2.0 OR ISC OR MIT) AND Zlib AND (Apache-2.0 WITH LLVM-exception OR Apache-2.0 OR MIT) AND CC0-1.0 AND ((Apache-2.0 OR MIT) AND Unicode-3.0) AND (Apache-2.0 OR BSD-2-Clause OR MIT) AND BSD-2-Clause AND (0BSD OR Apache-2.0 OR MIT) AND 0BSD AND ((Apache-2.0 OR MIT) AND BSD-3-Clause) AND (BSD-3-Clause OR MIT) AND (0BSD OR Apache-2.0) AND Unlicense AND ((Apache-2.0 OR MIT) AND Apache-2.0) AND (Apache-2.0 AND ISC) AND (Apache-2.0 OR BSL-1.0) AND (Apache-2.0 OR GPL-2.0-only) AND CDLA-Permissive-2.0 AND BSL-1.0 AND (Apache-2.0 OR BSD-3-Clause) AND (Apache-2.0 OR MIT OR Unlicense) AND OFL-1.1 AND CC-BY-4.0 AND CC-BY-SA-4.0
URL:            https://github.com/sonorahq/sonora
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
# The service's tarball keeps its other-platform and test-data binaries below.
# Source-Binary-Exception: vendor.tar.zst:vendor/ring-*/pregenerated/*.o -- other-platform: preassembled objects for the Windows nasm/win32n targets (Linux assembles the .S sources at build time); the Windows import libs and wasm objects are already dropped by cargo_vendor filter=true.
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading-*/tests/*.dll -- test-data: fixtures loaded only by libloading's Windows-only tests, never on Linux.
# Source-Binary-Exception: vendor.tar.zst:vendor/rquickjs-sys-*/vendor/wasi-libc/lib/libc.a -- other-platform: prebuilt wasm32-wasi libc archive used only when building QuickJS for WASI or wasm32-unknown-unknown targets, never for Linux.
# The remaining *.bin files are data read via include_bytes! or test fixtures.
BuildRequires:  bash-completion
BuildRequires:  cargo >= 1.100.0
BuildRequires:  cargo-packaging
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  fish
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  memory-constraints
BuildRequires:  pkgconfig
BuildRequires:  zsh
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
# wgpu loads Vulkan at run time; without a loader sonora starts and renders nothing
Requires:       libvulkan1
# software Vulkan fallback for machines without a hardware Vulkan driver
Recommends:     libvulkan_lvp
ExclusiveArch:  %{rust_tier1_arches}

%description
Sonora is a native music streaming client built with Rust and GPUI.
It supports Apple Music, Spotify, YouTube Music, Deezer,
Subsonic/Navidrome, and local music playback.

It provides gapless playback, audio normalization, shuffle,
synced lyrics, scrobbling, Discord Rich Presence, local music management,
system media controls, and native Linux/Wayland integration.

%package bash-completion
Summary:        Bash completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command-line completion support for %{name}.

%package zsh-completion
Summary:        Zsh completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
Zsh command-line completion support for %{name}.

%package fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
Fish command-line completion support for %{name}.

%prep
%autosetup -p1 -a1

# rust-toolchain.toml pins an exact toolchain and makes the build try to
# invoke rustup: drop it and build with the distribution rust
# (BuildRequires: cargo >= 1.100.0 keeps the floor honest).
rm -f rust-toolchain.toml

%build
%limit_build -m 2000
# the -- keeps rpm from reading cargo's flags as macro options (do not "fix").
%cargo_build -- --package sonora

./target/release/sonora completions bash > completions.bash
./target/release/sonora completions fish > completions.fish
./target/release/sonora completions zsh > completions.zsh

%install
install -D -m 0755 target/release/sonora %{buildroot}%{_bindir}/sonora

# Upstream publishes this desktop id on Flathub (see packaging/flatpak/):
# install the desktop file and metainfo under it.
sed -e 's/^Icon=sonora$/Icon=%{appid}/' -e 's/^StartupWMClass=sonora$/StartupWMClass=%{appid}/' assets/linux/sonora.desktop > %{appid}.desktop
sed -e "s/@VERSION@/%{version}/g" -e "s/@DATE@/$(date -I)/" packaging/flatpak/%{appid}.metainfo.xml > %{appid}.metainfo.xml
install -D -m 0644 %{appid}.desktop %{buildroot}%{_datadir}/applications/%{appid}.desktop
install -D -m 0644 %{appid}.metainfo.xml %{buildroot}%{_datadir}/metainfo/%{appid}.metainfo.xml

install -D -m 0644 assets/linux/sonora.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
for size in 16x16 22x22 24x24 32x32 48x48 64x64 128x128 256x256 512x512; do
  install -D -m 0644 assets/linux/icons/hicolor/$size/apps/sonora.png %{buildroot}%{_datadir}/icons/hicolor/$size/apps/%{appid}.png
done

install -D -m 0644 completions.bash %{buildroot}%{_datadir}/bash-completion/completions/sonora
install -D -m 0644 completions.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/sonora.fish
install -D -m 0644 completions.zsh %{buildroot}%{_datadir}/zsh/site-functions/_sonora

# %%license installs by basename, so the per-pack icon texts, the font
# licence and the widevine licences need names of their own.
cp assets/fonts/LICENSE.txt LICENSE.Inter.txt
cp assets/icons/LICENSE LICENSE.icons.txt
for pack in lucide iconoir remix solar common; do
  cp assets/icons/$pack/LICENSE LICENSE.icons.$pack.txt
done
cp assets/widevine/LICENSE LICENSE.widevine.txt
cp assets/widevine/LICENSE.chromium-cdm LICENSE.widevine-cdm.txt

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
# The cargo suite is not run: the player tests want audio devices, a Wayland
# or X11 display and live provider accounts, none of which a build worker has.
%{buildroot}%{_bindir}/sonora --version

%files
%license COPYING docs/THIRD-PARTY.md LICENSE.Inter.txt LICENSE.icons.txt LICENSE.icons.lucide.txt LICENSE.icons.iconoir.txt LICENSE.icons.remix.txt LICENSE.icons.solar.txt LICENSE.icons.common.txt LICENSE.widevine.txt LICENSE.widevine-cdm.txt
%doc README.md CHANGELOG.md
%{_bindir}/sonora
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/metainfo/%{appid}.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/%{appid}.svg
%{_datadir}/icons/hicolor/16x16/apps/%{appid}.png
%{_datadir}/icons/hicolor/22x22/apps/%{appid}.png
%{_datadir}/icons/hicolor/24x24/apps/%{appid}.png
%{_datadir}/icons/hicolor/32x32/apps/%{appid}.png
%{_datadir}/icons/hicolor/48x48/apps/%{appid}.png
%{_datadir}/icons/hicolor/64x64/apps/%{appid}.png
%{_datadir}/icons/hicolor/128x128/apps/%{appid}.png
%{_datadir}/icons/hicolor/256x256/apps/%{appid}.png
%{_datadir}/icons/hicolor/512x512/apps/%{appid}.png

%files bash-completion
%{_datadir}/bash-completion/completions/sonora

%files zsh-completion
%{_datadir}/zsh/site-functions/_sonora

%files fish-completion
%{_datadir}/fish/vendor_completions.d/sonora.fish

%changelog
