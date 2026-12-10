#
# spec file for package zapfast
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


Name:           zapfast
Version:        0.22.0
Release:        0
Summary:        Native WhatsApp desktop client
# Legal-Review-Notice: re-derived over the vendored tree with
# `cargo tree --offline -p zapfast -e normal` (622 nodes); upstream is MIT:
# - GPL-2.0-only: Pidgin sounds in assets/sounds built in (src/notify.rs);
#   dual-licensed self_cell is taken as Apache-2.0.
# - OFL-1.1: NotoColorEmoji.ttf plus InterVariable.ttf (fastframe-fonts).
# - ISC: Lucide SVGs vendored in fastframe-icons ("MIT AND ISC").
# - MPL-2.0: symphonia* (rodio audio) and option-ext (config dirs);
#   vendor.tar.zst ships in the src.rpm.
# - Ubuntu-font-1.0: Ubuntu-Light.ttf behind Inter in egui's default fonts.
# - Unicode-3.0: emojis shortcode data linked by the binary.
# - Apache-2.0: winit, cpal and other Apache-2.0-only crates upstream links.
License:        Apache-2.0 AND GPL-2.0-only AND ISC AND MIT AND MPL-2.0 AND OFL-1.1 AND Ubuntu-font-1.0 AND Unicode-3.0
URL:            https://github.com/crmne/zapfast
Source0:        https://github.com/crmne/zapfast/archive/refs/tags/v%{version}.tar.gz#/zapfast-%{version}.tar.gz
# Vendored tree: rusqlite links system sqlcipher (patched features, so no
# openssl-src/-sys is vendored); upstream-built objects and test-only fixtures
# removed (ring prebuilts, vcpkg and system-deps test data; checksum keys dropped).
Source1:        vendor.tar.zst
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading-*/tests/*.dll -- test-data: fixtures the libloading suite loads in its own Windows-only tests
# PATCH-FIX-OPENSUSE system-sqlcipher.patch -- link the distro SQLCipher instead of
# compiling OpenSSL sources in: the vendored-openssl feature pulls openssl-src.
Patch0:         system-sqlcipher.patch
BuildRequires:  c++_compiler
BuildRequires:  c_compiler
# The updater test builds a reqwest client, which loads the system CA bundle.
BuildRequires:  ca-certificates-mozilla
BuildRequires:  cargo >= 1.98
BuildRequires:  cargo-packaging
BuildRequires:  cmake
BuildRequires:  hicolor-icon-theme
BuildRequires:  liberation-fonts
BuildRequires:  make
BuildRequires:  memory-constraints
# ring runs perlasm through perl at build time; spec-cleaner --perl would
# explode this tool dep into hundreds of perl(...) lines, so it stays literal.
BuildRequires:  perl
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(sqlcipher)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
BuildRequires:  rust >= 1.98
# winit and glutin dlopen these at runtime, past the rpm dependency generator;
# soname capabilities, since package-name lib deps are a factory-auto decline
Requires:       libEGL.so.1
Requires:       libGL.so.1
Requires:       libX11-xcb.so.1
Requires:       libX11.so.6
Requires:       libXcursor.so.1
Requires:       libXi.so.6
Requires:       libXrender.so.1
Requires:       libdbus-1.so.3
Requires:       libwayland-client.so.0
Requires:       libwayland-egl.so.1
Requires:       libxcb.so.1
Requires:       libxkbcommon-x11.so.0
Requires:       libxkbcommon.so.0
ExclusiveArch:  x86_64 aarch64

%description
ZapFast is a fast, native WhatsApp desktop client written in Rust.
Link a device with the QR code or a phone number; chats sync to an
encrypted local archive. The in-app updater refuses package-managed
copies, so updates arrive through the package manager.

%prep
%autosetup -p1 -a1
rm -f rust-toolchain.toml

%build
%limit_build -m 2000
export CARGO_NET_OFFLINE=true
export CARGO_INCREMENTAL=0
# Upstream's release profile sets strip; keep DWARF for the debuginfo packages.
export CARGO_PROFILE_RELEASE_STRIP=false
%cargo_build

%install
install -Dm0755 target/release/zapfast %{buildroot}%{_bindir}/zapfast
install -Dm0644 packaging/applications/zapfast.desktop %{buildroot}%{_datadir}/applications/zapfast.desktop
install -Dm0644 packaging/icons/zapfast.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/zapfast.svg
install -Dm0644 contrib/omarchy/zapfast.json.tpl %{buildroot}%{_datadir}/zapfast/omarchy/zapfast.json.tpl
install -Dm0755 contrib/omarchy/zapfast-theme %{buildroot}%{_datadir}/zapfast/omarchy/zapfast-theme

%check
# Upstream's own check target (headless layout tests; liberation-fonts covers
# the RTL tests' system-font search). No test needs the network; the portal
# test is #[ignore]d upstream.
export CARGO_NET_OFFLINE=true
%{cargo_test -- --features demo}

%files
%license LICENSE THIRD-PARTY-NOTICES.md
%doc README.md
%{_bindir}/zapfast
%{_datadir}/applications/zapfast.desktop
%{_datadir}/icons/hicolor/scalable/apps/zapfast.svg
%{_datadir}/zapfast/

%changelog
