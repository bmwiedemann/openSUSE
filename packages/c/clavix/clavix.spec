#
# spec file for package clavix
#
# Copyright (c) 2026 Paolo Stivanin
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

Name:           clavix
Version:        0.41.1
Release:        0
Summary:        Desktop client for Vaultwarden and Bitwarden
# GPL-3.0-or-later is Clavix itself. The rest is bundled in the binary: the statically linked
# crates (checked with `cargo tree -e normal --format '{l}'`, picking the MIT or Apache-2.0
# side of every OR) and the web UI (SIL OFL fonts, MIT and Apache-2.0 JS)
License:        GPL-3.0-or-later AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND MIT AND MPL-2.0 AND OFL-1.1 AND Unicode-3.0 AND Zlib
Group:          Productivity/Security
URL:            https://github.com/clavix-org/clavix
# created by OBS service, from the upstream release tag
Source0:        clavix-%{version}.tar.zst
# created by prepare-vendor.sh (see there for the version bump workflow)
Source1:        vendor.tar.zst
# the web UI (build/), built and attested by upstream's release workflow (checked by
# prepare-vendor.sh)
Source2:        https://github.com/clavix-org/clavix/releases/download/v%{version}/clavix-%{version}-frontend.tar.gz
Source99:       prepare-vendor.sh
Source100:      clavix-rpmlintrc

BuildRequires:  AppStream
BuildRequires:  cargo
BuildRequires:  cargo-packaging >= 1.2.0+3
BuildRequires:  desktop-file-utils
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  zstd
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(javascriptcoregtk-4.1)
BuildRequires:  pkgconfig(libsoup-3.0)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(webkit2gtk-4.1)
# dlopen()ed by the tray icon code, so rpm cannot detect it
Requires:       libayatana-appindicator3-1

%description
Clavix is a desktop client for Vaultwarden and Bitwarden servers, built with
Tauri and SvelteKit. It supports TOTP, WebAuthn, YubiKey unlock, an SSH agent
and KeePass imports.

%prep
%autosetup -p1 -a1
# %%autosetup honours only the last -a, so unpack the web UI (build/) separately
%setup -T -D -a2

%build
export CARGO_TERM_VERBOSE=true
# link the system libsqlite3 instead of the copy rusqlite's "bundled" feature compiles in
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
# the cargo-packaging in Tumbleweed sets this in %%__cargo; 1.2.0 (Leap 16.x) does not, and
# cargo then puts target/ under src-tauri/, where %%install does not look
export CARGO_TARGET_DIR=%{_builddir}/%{buildsubdir}/target

# custom-protocol makes the binary serve the embedded ../build (Source2) instead of devUrl;
# without the default update-check feature the binary never asks GitHub for a newer release,
# updates come through the package manager. It also leaves out the default phone-approval
# feature (Clavix Approve phone pairing); its git dependency is vendored anyway, as --frozen
# needs every source of Cargo.lock
cd src-tauri
%{cargo_build} --frozen --no-default-features --features tauri/custom-protocol

%install
install -pvDm755 target/release/clavix %{buildroot}%{_bindir}/clavix
install -pvDm644 packaging/linux/clavix.desktop %{buildroot}%{_datadir}/applications/clavix.desktop
install -pvDm644 packaging/linux/org.clavix.Clavix.metainfo.xml %{buildroot}%{_datadir}/metainfo/org.clavix.Clavix.metainfo.xml
install -pvDm644 src-tauri/icons/32x32.png %{buildroot}%{_datadir}/icons/hicolor/32x32/apps/clavix.png
install -pvDm644 src-tauri/icons/128x128.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/clavix.png
install -pvDm644 src-tauri/icons/128x128@2x.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/clavix.png
install -pvDm644 src-tauri/icons/icon.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/clavix.png
install -pvDm644 assets/clavix-logo.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/clavix.svg

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/clavix.desktop
appstreamcli validate --no-net %{buildroot}%{_datadir}/metainfo/org.clavix.Clavix.metainfo.xml

# as in the build section, or cargo reruns the libsqlite3-sys build script with the bundled copy
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export CARGO_TARGET_DIR=%{_builddir}/%{buildsubdir}/target
# same features as the build, so that the release build is reused
cd src-tauri
%{cargo_test} --frozen --release --workspace --lib --no-default-features --features tauri/custom-protocol

%files
%license LICENSE
%license build/THIRD_PARTY_LICENSES.txt
%doc README.md
%{_bindir}/clavix
%{_datadir}/applications/clavix.desktop
%{_datadir}/icons/hicolor/*/apps/clavix.png
%{_datadir}/icons/hicolor/scalable/apps/clavix.svg
%{_datadir}/metainfo/org.clavix.Clavix.metainfo.xml

%changelog
