#
# spec file for package rusty-teams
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

Name:           rusty-teams
Version:        0.11.0
Release:        0
Summary:        Native Microsoft Teams chat client (chat-only build)
# Legal-Review-Notice: licence set re-derived against the vendored tree linked into teams ("cargo tree -p app -e normal", 902 crates):
#  - MPL-2.0 covers cssparser, cssparser-macros, dtoa-short, option-ext, selectors, spellbook and the symphonia crates; section 3.2 source availability via vendor.tar.zst in the src.rpm.
#  - OFL-1.1 covers the fonts under crates/app/assets/fonts, embedded in the binary; Unicode-3.0 is linked as-is.
#  - self_cell is "Apache-2.0 OR GPL-2.0-only"; the Apache-2.0 side is taken, so no GPL code is linked.
#  - Permissive linked licences not enumerated in License:: BSD-2-Clause, BSD-3-Clause, ISC, Zlib, Unlicense, CC0-1.0, 0BSD, CDLA-Permissive-2.0, bzip2-1.0.6.
#  - No webrtc/ONNX code or models in sources or build (see README.suse-maint.md); download_webrtc can never run.
License:        MIT AND Apache-2.0 AND MPL-2.0 AND OFL-1.1 AND Unicode-3.0
URL:            https://github.com/danieldaeschle/rusty-teams
# Repacked source -- see README.suse-maint.md for full provenance.
# Source-Binary-Exception: rusty-teams-0.11.0.tar.zst:crates/app/assets/fonts/*.ttf -- data assets: OFL-1.1 fonts embedded by the application
# Source-Binary-Exception: rusty-teams-0.11.0.tar.zst:crates/app/assets/icon/teams-fast.ico -- other-platform: Windows icon, unused on Linux
# Source-Binary-Exception: rusty-teams-0.11.0.tar.zst:crates/app/assets/icon/*.png -- data assets: application icon
# Source-Binary-Exception: rusty-teams-0.11.0.tar.zst:crates/app/assets/fluent-emoji/*.png -- data assets: emoji images embedded by the application
# Source-Binary-Exception: vendor.tar.zst:vendor/*/pregenerated/* -- other-platform: Windows objects in vendored crates, unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/aws-lc-sys/builder/prebuilt-nasm/* -- other-platform: Windows MSVC objects, unused on Linux (Linux builds compile aws-lc from C sources)
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading/tests/*.dll -- other-platform: Windows DLLs loaded only by libloading's Windows test runs, unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/vcpkg/test-data/** -- other-platform: Windows/macOS/iOS install fixtures for vcpkg's own tests, unused on Linux
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
Source999:      README.suse-maint.md
# PATCH-FIX-OPENSUSE rusty-teams-0.9.0-calling-excision.patch mpluskal@suse.com -- chat-only build: stub calling crate, unbundle rusqlite (see README.suse-maint.md)
Patch0:         rusty-teams-0.9.0-calling-excision.patch
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  cmake
BuildRequires:  hicolor-icon-theme
BuildRequires:  memory-constraints
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)
Recommends:     (chromium or MozillaFirefox)
Recommends:     vulkan-loader
ExclusiveArch:  %{rust_tier1_arches}

%description
Rusty Teams is a fast, native Microsoft Teams client written in
Rust on GPUI. It signs in through a Teams web page in the user's
own installed browser (Chromium over CDP or Firefox over WebDriver
BiDi; no browser is bundled), caches chats locally and renders
them natively.

This openSUSE build is chat-only: voice/video calling is excised
(see Patch0), because the upstream calling stack links a prebuilt
libwebrtc fetched at build time. Chat, channels, meeting browsing
and notifications work; starting or joining a call reports that
calling is not available in this build.

%prep
%autosetup -p1 -a1
# The path-patched gpui forks shipped in Source0 under vendor/ carry no
# .cargo-checksum.json (cargo_vendor does not copy path crates), but the
# vendored-sources directory replacement requires one per crate in vendor/.
for d in vendor/*/; do
  test -f "$d/.cargo-checksum.json" || echo '{"files":{}}' > "$d/.cargo-checksum.json"
done

%build
%limit_build -m 8000
%{cargo_build}

%check
%{cargo_test} -p calling

%install
install -D -m 0755 target/release/teams %{buildroot}%{_bindir}/teams
install -D -m 0644 packaging/linux/rusty-teams.desktop %{buildroot}%{_datadir}/applications/rusty-teams.desktop
install -d %{buildroot}%{_datadir}/icons/hicolor
cp -a packaging/linux/hicolor/. %{buildroot}%{_datadir}/icons/hicolor/
sed -e 's/@VERSION@/%{version}/g' -e 's/@DATE@/2026-12-19/' packaging/linux/rusty-teams.metainfo.xml.in > io.github.danieldaeschle.RustyTeams.metainfo.xml
install -D -m 0644 io.github.danieldaeschle.RustyTeams.metainfo.xml %{buildroot}%{_datadir}/metainfo/io.github.danieldaeschle.RustyTeams.metainfo.xml
install -D -m 0644 %{_sourcedir}/README.suse-maint.md %{buildroot}%{_docdir}/%{name}/README.suse-maint.md

%files
%license LICENSE
%doc README.md
%{_docdir}/%{name}/README.suse-maint.md
%{_bindir}/teams
%{_datadir}/applications/rusty-teams.desktop
%{_datadir}/icons/hicolor/*/apps/rusty-teams.png
%{_datadir}/metainfo/io.github.danieldaeschle.RustyTeams.metainfo.xml

%changelog
