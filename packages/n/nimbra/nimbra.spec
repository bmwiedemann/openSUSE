#
# spec file for package nimbra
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


Name:           nimbra
Version:        0.1.89
Release:        0
Summary:        A calm, fast native email client
# Legal-Review-Notice: Nimbra itself is GPL-3.0-or-later, but the binaries
# statically link the vendored Rust dependencies.
# - MPL-2.0 from cssparser, selectors, cssparser-macros, dtoa-short
#   and option-ext; vendor.tar.zst ships in the src.rpm.
# - the embedded Geist and Instrument Serif fonts are OFL-1.1.
# - LGPL-2.1-or-later from wayland-protocols-plasma blur bindings (crate
#   declared MIT, from KDE's blur.xml); source ships in the src.rpm.
# - everything else linked is permissive; the freetype2 amalgam is
#   system-linked while SQLCipher 4.21.0 builds from vendor.tar.zst.
License:        GPL-3.0-or-later AND OFL-1.1 AND Apache-2.0 AND MPL-2.0 AND LGPL-2.1-or-later AND Unicode-3.0 AND ISC AND BSD-2-Clause AND BSD-3-Clause AND CDLA-Permissive-2.0 AND Zlib AND CC0-1.0 AND blessing AND WTFPL
URL:            https://github.com/nimbra-mail/desktop
Source0:        https://github.com/nimbra-mail/desktop/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
# vendor.tar.zst is cargo_vendor output with the freetype2 tree
# stripped (system freetype2 is linked; checksum entries updated).
# Source-Binary-Exception: vendor.tar.zst:vendor/windows_*/lib/* -- other-platform: Windows import libraries unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/ring-*/pregenerated/*.o -- other-platform: Windows COFF objects for builds without nasm
# Source-Binary-Exception: vendor.tar.zst:vendor/aws-lc-sys-*/builder/prebuilt-nasm/* -- other-platform: Windows COFF objects for builds without nasm
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading-*/tests/*.dll -- other-platform: Windows test binaries unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/winapi-*-pc-windows-gnu-*/lib/* -- other-platform: Windows MinGW import libraries unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/webview2-com-sys-*/*/* -- other-platform: Windows loader binaries unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/src/rt/*.a -- other-platform: wasm32 relocatable objects unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/src/rt/*.o -- other-platform: wasm32 relocatable objects unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/wasi-cli@0.2.0.wasm -- other-platform: wasm32 doc-example module unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/wry-*/examples/custom_protocol/wasm.wasm -- other-platform: wasm32 example asset unused on Linux
# The ten patched crates (Source2-11), unpacked to third_party/gpui in %%prep.
Source2:        https://static.crates.io/crates/gpui/gpui-0.3.0.crate
Source3:        https://static.crates.io/crates/gpui_platform_apple/gpui_platform_apple-0.3.0.crate
Source4:        https://static.crates.io/crates/gpui_platform_linux/gpui_platform_linux-0.3.0.crate
Source5:        https://static.crates.io/crates/gpui_platform_macos/gpui_platform_macos-0.3.0.crate
Source6:        https://static.crates.io/crates/gpui_platform_windows/gpui_platform_windows-0.3.0.crate
Source7:        https://static.crates.io/crates/gpui_renderer_d3d11/gpui_renderer_d3d11-0.3.0.crate
Source8:        https://static.crates.io/crates/accesskit_unix/accesskit_unix-0.22.1.crate
Source9:        https://static.crates.io/crates/accesskit_atspi_common/accesskit_atspi_common-0.19.1.crate
Source10:       https://static.crates.io/crates/gpui_renderer_wgpu/gpui_renderer_wgpu-0.3.0.crate
Source11:       https://static.crates.io/crates/cosmic-text/cosmic-text-0.19.0.crate
# PATCH-FIX-OPENSUSE gpui.patch pluskalm@suse.com -- apply Nimbra's GPUI patch to the vendored crates in %%prep
Patch0:         gpui.patch
# PATCH-FIX-UPSTREAM nimbra-tests-flush-deadline.patch https://github.com/nimbra-mail/desktop/pull/1519 -- 5s flush_store deadline in the new server_waits test exceeded on slow ARM workers; raise to 60s (test only)
Patch1:         nimbra-tests-flush-deadline.patch
BuildRequires:  cargo-packaging
BuildRequires:  cargo1.100
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  memory-constraints
BuildRequires:  patch
BuildRequires:  pkgconfig
BuildRequires:  rust1.100
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2) >= 24.3.18
BuildRequires:  pkgconfig(gio-2.0) >= 2.56
BuildRequires:  pkgconfig(glib-2.0) >= 2.56
BuildRequires:  pkgconfig(libssl)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wpe-platform-2.0)
BuildRequires:  pkgconfig(wpe-platform-headless-2.0)
BuildRequires:  pkgconfig(wpe-webkit-2.0)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
Requires:       (mesa-dri-drivers or Mesa-dri)
Requires:       bubblewrap
Requires:       glib-networking
Requires:       hicolor-icon-theme
Requires:       libEGL.so.1()(64bit)
Requires:       libGLESv2.so.2()(64bit)
Requires:       libvulkan.so.1()(64bit)
Requires:       libwayland-client0
Requires:       xdg-dbus-proxy
# ring, aws-lc-sys and sqlcipher compile from their bundled sources:
# nimbra-core pins rusqlite/bundled-sqlcipher with no system switch,
# and Factory's sqlcipher lacks the FTS5 the store needs.
Provides:       bundled(aws-lc-sys) = 0.48.0
Provides:       bundled(ring) = 0.17.14
Provides:       bundled(sqlcipher) = 4.21.0
ExclusiveArch:  %{rust_tier1_arches}

%description
Nimbra is a native email client written in Rust and drawn on the GPU.
Gmail, Microsoft and any IMAP account live in one place, mail is kept on
the computer in an encrypted store readable offline, and every action is
one key.

%prep
%setup -q -n desktop-%{version} -a 1
# Assemble third_party/gpui from the ten pristine crates, as gpui-patch.sh sync does.
mkdir -p third_party/gpui
for entry in "gpui 0.3.0 %{SOURCE2}" "gpui_platform_apple 0.3.0 %{SOURCE3}" "gpui_platform_linux 0.3.0 %{SOURCE4}" "gpui_platform_macos 0.3.0 %{SOURCE5}" "gpui_platform_windows 0.3.0 %{SOURCE6}" "gpui_renderer_d3d11 0.3.0 %{SOURCE7}" "accesskit_unix 0.22.1 %{SOURCE8}" "accesskit_atspi_common 0.19.1 %{SOURCE9}" "gpui_renderer_wgpu 0.3.0 %{SOURCE10}" "cosmic-text 0.19.0 %{SOURCE11}"; do
  set -- $entry
  tar -xzf "$3" -C third_party/gpui
  mv "third_party/gpui/$1-$2" "third_party/gpui/$1"
  rm -f "third_party/gpui/$1/.cargo_vcs_info.json"
done
%patch -P 0 -p1
%patch -P 1 -p1

%build
%limit_build -m 2000
export CARGO_NET_OFFLINE=true
# Upstream's strip/LTO profile: strip=true would empty debuginfo, and
# fat LTO OOM-kills rustc on the 16G worker; keep DWARF, build without LTO.
export CARGO_PROFILE_RELEASE_STRIP=none
export CARGO_PROFILE_RELEASE_LTO=false
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
# NIMBRA_UPDATE_FEED stays unset so the self-updater is fully inert.
%{cargo_build}

%install
install -Dm755 target/release/nimbra %{buildroot}%{_bindir}/nimbra
install -Dm755 target/release/nimbra-mcp %{buildroot}%{_bindir}/nimbra-mcp
install -Dm644 linux/com.riangle.nimbra.desktop %{buildroot}%{_datadir}/applications/com.riangle.nimbra.desktop
install -Dm644 linux/com.riangle.nimbra.metainfo.xml %{buildroot}%{_datadir}/metainfo/com.riangle.nimbra.metainfo.xml
# Upstream's stock icon and 56-char caption fail appstream-util validation.
sed -i 's|<icon type="stock">com.riangle.nimbra</icon>|<icon type="cached" width="64" height="64">com.riangle.nimbra.png</icon>|' %{buildroot}%{_datadir}/metainfo/com.riangle.nimbra.metainfo.xml
sed -i 's|<caption>A conversation, with the split inbox and the thread list</caption>|<caption>Conversation with the split inbox and thread list</caption>|' %{buildroot}%{_datadir}/metainfo/com.riangle.nimbra.metainfo.xml
for size in 16 32 48 64 128 256 512; do
  install -Dm644 "linux/icons/${size}x${size}/com.riangle.nimbra.png" "%{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/com.riangle.nimbra.png"
done

%check
export CARGO_NET_OFFLINE=true
# The suite accumulates descriptors and hits the 4096 hard limit after
# ~1100 tests; run it in shards of 200 exact tests (fresh processes).
ulimit -n "$(ulimit -Hn)"
%cargo_test -- -- --list 2>/dev/null | sed -n 's/: test$//p' | sort -u > test-list.txt
test -s test-list.txt
ntests=$(wc -l < test-list.txt)
for ((start = 1; start <= ntests; start += 200)); do
  %cargo_test -- -- --exact $(sed -n "${start},$((start + 199))p" test-list.txt)
done

%files
%license LICENSE assets/fonts/OFL-Geist.txt assets/fonts/OFL-InstrumentSerif.txt
%doc README.md CHANGELOG.md
%{_bindir}/nimbra
%{_bindir}/nimbra-mcp
%{_datadir}/applications/com.riangle.nimbra.desktop
%{_datadir}/metainfo/com.riangle.nimbra.metainfo.xml
%dir %{_datadir}/icons/hicolor
%dir %{_datadir}/icons/hicolor/16x16
%dir %{_datadir}/icons/hicolor/16x16/apps
%dir %{_datadir}/icons/hicolor/32x32
%dir %{_datadir}/icons/hicolor/32x32/apps
%dir %{_datadir}/icons/hicolor/48x48
%dir %{_datadir}/icons/hicolor/48x48/apps
%dir %{_datadir}/icons/hicolor/64x64
%dir %{_datadir}/icons/hicolor/64x64/apps
%dir %{_datadir}/icons/hicolor/128x128
%dir %{_datadir}/icons/hicolor/128x128/apps
%dir %{_datadir}/icons/hicolor/256x256
%dir %{_datadir}/icons/hicolor/256x256/apps
%dir %{_datadir}/icons/hicolor/512x512
%dir %{_datadir}/icons/hicolor/512x512/apps
%{_datadir}/icons/hicolor/*/apps/com.riangle.nimbra.png

%changelog
