#
# spec file for package codenomad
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

# The 2.0.0 rewrite (Rune desktop + Rust server, no Node runtime) disables the node dep generator so vendored package.json files emit no bogus npm(...) deps - nothing JS ships.
%global __nodejs_provides %{nil}
%global __nodejs_requires %{nil}
Name:           codenomad
Version:        2.1.0
Release:        0
Summary:        AI coding command center (Rune desktop)
# Upstream is MIT. License derived over the shipped trees (offline cargo metadata reachability for codenomad-rune-app on Linux+wasm32 and codenomad-rs, 411+285 crates; offered alternatives listed, as before).
# Apache-2.0 WITH LLVM-exception via rustix/linux-raw-sys family, BSL-1.0 via ring, CDLA-Permissive-2.0 via webpki-roots/webpki-root-certs cert bundles, Unicode-3.0 via ICU crates, OFL-1.1 = Inter/Plex fonts (embedded + public/); GPL-2.0-only is self_cell's alternative shipped under Apache-2.0, LGPL-2.1-or-later r-efi's under MIT/Apache-2.0; MPL-2.0 via avif-parse. Re-derive on every bump.
License:        MIT AND Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND ISC AND BSD-3-Clause AND 0BSD AND MIT-0 AND CC0-1.0 AND Unicode-3.0 AND Zlib AND Unlicense AND CDLA-Permissive-2.0 AND BSL-1.0 AND OFL-1.1 AND GPL-2.0-only AND LGPL-2.1-or-later AND MPL-2.0
URL:            https://github.com/NeuralNomadsAI/CodeNomad
Source0:        %{name}-%{version}.tar.gz
# Root-workspace vendor tree: /usr/lib/obs/service/cargo_vendor --src CodeNomad-2.1.0 --outdir vendor-out --compression zst --tag crates --update false
# Repack: only rune-highlights' highlights.wasm removed (+.cargo-checksum.json repair), rebuilt in %%build from Source5.
Source1:        vendor-crates.tar.zst
# server-rs vendor tree (standalone workspace): the OBS service cannot vendor it (path dep codenomad-tls-pin escapes its temp root), so plain (cd packages/server-rs && cargo vendor --locked vendor-server-out), repacked under vendor-crates/ and kept as a separate tree (%%prep appends its source replacement).
# The path dep resolves against crates/codenomad-tls-pin in Source0.
Source2:        vendor-server.tar.zst
# wasm-bindgen-cli deps vendor tree (cargo vendor --locked in the Source4 crate), repacked under vendor-crates/, kept separate (own .cargo/config.toml in %%prep); same deletions+repair (vcpkg test-data, walrus bench fixture).
Source3:        vendor-wbindgen.tar.zst
# wasm-bindgen-cli 0.2.130 from crates.io (upstream Cargo.lock pin; Factory ships only 0.2.100): https://crates.io/api/v1/crates/wasm-bindgen-cli/0.2.130/download
Source4:        wasm-bindgen-cli-0.2.130.tar.gz
# @pierre/highlights 0.7.0 WAT sources (packages/highlights/src + packages/wat-tools/{core.ts,highlights.ts,index.ts,wat} of pierre tag highlights-v0.7.0, repacked); wat-tools patched via Source15 to drive system wat2wasm (Source7) - its unoptimized output is what rune-highlights embeds.
Source5:        pierre-highlights-0.7.0.tar.gz
# Rune tools/mermaid-wasm + crates/rune-mermaid (+ rune-alloc sort.rs/sort_tests.rs) subtree at the Cargo.toml-pinned rev (9ae5def0, repacked); builds mermaid.wasm in %%build.
Source6:        rune-9ae5def0-tools.tar.gz
# wabt 1.0.39 sources (@pierre/highlights' pinned version; no Factory package; two unused .wasm test modules stripped at repack), built in %%build for wat2wasm only: https://github.com/WebAssembly/wabt/archive/refs/tags/1.0.39.tar.gz
Source7:        wabt-1.0.39.tar.gz
# PicoSHA2 header at wabt 1.0.39's submodule pin (the GitHub archive
# leaves third_party/picosha2 empty); copied in %%prep. MIT, upstream:
# https://github.com/okdshin/PicoSHA2/archive/27fcf6979298949e8a462e16d09a0351c18fcaf2.tar.gz
Source8:        picosha2-27fcf697.tar.gz
# Driver that builds highlights.wasm from Source5 (see Source5).
Source14:       codenomad-build-highlights.mjs
# wat-tools patch for Source5 (system wat2wasm, no Binaryen pass), applied manually in %%prep - it does not apply to Source0, hence a Source:, not a Patch:.
Source15:       codenomad-highlights-wat2wasm.patch
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/webview2-com-sys-0.39.1/*/*.lib -- other-platform: Windows MSVC import libraries, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/windows_*_msvc-0.52.6/lib/windows.0.52.0.lib -- other-platform: Windows MSVC import libraries, never used on Linux
# Source-Binary-Exception: vendor-server.tar.zst:vendor-crates/windows_*_msvc/lib/windows.0.52.0.lib -- other-platform: Windows MSVC import libraries, never used on Linux
# Source-Binary-Exception: vendor-wbindgen.tar.zst:vendor-crates/windows_*_msvc/lib/windows.0.52.0.lib -- other-platform: Windows MSVC import libraries, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/winapi-i686-pc-windows-gnu-0.4.0/lib/*.a -- other-platform: MinGW Windows import libraries, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/winapi-x86_64-pc-windows-gnu-0.4.0/lib/*.a -- other-platform: MinGW Windows import libraries, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/windows_*_gnu*-0.52.6/lib/libwindows.0.52.0.a -- other-platform: MinGW Windows import libraries, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/webview2-com-sys-0.39.1/*/WebView2Loader.dll -- other-platform: Windows WebView2 loader DLLs, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/ring-0.17.14/pregenerated/*.o -- other-platform: Windows COFF object files, Linux builds ring from shipped .S
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/system-deps-6.2.2/src/tests/lib/libteststatic.a -- test-data: empty test fixture under src/tests, never built or linked
# Source-Binary-Exception: vendor-server.tar.zst:vendor-crates/aws-lc-sys/builder/prebuilt-nasm/*.obj -- other-platform: Windows COFF object files, never used on Linux
# Source-Binary-Exception: vendor-server.tar.zst:vendor-crates/ring/pregenerated/*.o -- other-platform: Windows COFF object files, Linux builds ring from shipped .S
# Source-Binary-Exception: vendor-server.tar.zst:vendor-crates/windows_*_gnu*/lib/libwindows.0.52.0.a -- other-platform: MinGW Windows import libraries, never used on Linux
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/vcpkg-0.2.15/test-data/** -- test-data: vcpkg crate Windows test fixtures, never built or run on Linux
# Source-Binary-Exception: vendor-server.tar.zst:vendor-crates/vcpkg/test-data/** -- test-data: vcpkg crate Windows test fixtures, never built or run on Linux
# Source-Binary-Exception: vendor-wbindgen.tar.zst:vendor-crates/vcpkg/test-data/** -- test-data: vcpkg crate Windows test fixtures, never built or run on Linux
# PATCH-FIX-OPENSUSE codenomad-offline-web-bundle.patch: drop sharp
# (favicon overlay + icon resizes, cosmetic), redirect the mermaid
# guest to Source6, fix the versioned path.
Patch0:         %{name}-offline-web-bundle.patch
# PATCH-FIX-UPSTREAM codenomad-fixture-deadlines.patch gh#NeuralNomadsAI/CodeNomad#3832 -- load-tolerant test fixture deadlines
Patch1:         %{name}-fixture-deadlines.patch
# PATCH-FIX-UPSTREAM codenomad-suite-fixture-deadlines.patch gh#NeuralNomadsAI/CodeNomad#3840 -- suite-wide 5s test poll budgets raised to 30s; reopen tests poll for the settled place
Patch2:         %{name}-suite-fixture-deadlines.patch
# Distro default Node.js via nodejs-common file deps (boo#1289933):
# literal paths - the scheduler does not expand the bindir macro
# here. Build time only: the web bundle scripts run under it.
BuildRequires:  /usr/bin/node
BuildRequires:  cargo-packaging
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  memory-constraints
BuildRequires:  patch
BuildRequires:  pkgconfig
# 1.99.1 is upstream's pinned toolchain (BUILD.md); the wasm32
# stdlib ships in the same rust package on Tumbleweed.
BuildRequires:  rust >= 1.99.1
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(libsoup-3.0)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(webkit2gtk-4.1)
BuildRequires:  pkgconfig(x11)
Requires:       opencode >= 2.6.7
# The server shells out to git for repo features (clone, worktrees,
# rev-parse) and runs directory-only without it.
Recommends:     git-core
ExclusiveArch:  x86_64 aarch64
# x86_64-only asm in the vendored deps (aws-lc/rav1e class code).
%ifarch x86_64
BuildRequires:  nasm
%endif

%description
CodeNomad desktop client (Rune flavor): a Rust desktop app with a
standalone Rust server for AI coding agents, plus the WASM web
bundle the server serves to browsers. No Node.js runtime is
needed or shipped; updates flow via RPM (the in-app self-updater
stays disabled in unsigned builds) and the OpenCode CLI is the
system opencode package.

%prep
%autosetup -p1 -n CodeNomad-%{version}
# Vendor trees; Source1's .cargo/config.toml (source replacements +
# the Windows MSVC rustflags block) must win over upstream's.
tar --zstd -xf %{SOURCE1}
mkdir -p vendor-server vendor-wbindgen packages/server-rs/.cargo
tar --zstd -xf %{SOURCE2} -C vendor-server
tar --zstd -xf %{SOURCE3} -C vendor-wbindgen
printf '\n[source.crates-io]\nreplace-with = "vendored-sources"\n[source.vendored-sources]\ndirectory = "../../vendor-server/vendor-crates"\n' >> packages/server-rs/.cargo/config.toml
# @pierre/highlights sources for the highlights.wasm rebuild.
mkdir -p pierre-highlights
tar xzf %{SOURCE5} -C pierre-highlights --strip-components=1
patch -p1 -d pierre-highlights < %{SOURCE15}
# Rune mermaid guest sources.
mkdir -p rune-tools
tar xzf %{SOURCE6} -C rune-tools --strip-components=1
# wasm-bindgen-cli source (own workspace, kept out of the root one).
tar xzf %{SOURCE4}
printf '\n[workspace]\n' >> wasm-bindgen-cli-0.2.130/Cargo.toml
mkdir -p wasm-bindgen-cli-0.2.130/.cargo
printf '[source.crates-io]\nreplace-with = "vendored-sources"\n[source.vendored-sources]\ndirectory = "../vendor-wbindgen/vendor-crates"\n' > wasm-bindgen-cli-0.2.130/.cargo/config.toml
# wabt sources (cmake build in %%build).
tar xzf %{SOURCE7}
tar xzf %{SOURCE8}
cp PicoSHA2-27fcf6979298949e8a462e16d09a0351c18fcaf2/picosha2.h wabt-1.0.39/third_party/picosha2/
cp %{SOURCE14} codenomad-build-highlights.mjs

%build
%limit_build -m 2000
export CARGO_NET_OFFLINE=true
# wat2wasm from source (Source7).
cmake -S wabt-1.0.39 -B wabt-build -DCMAKE_BUILD_TYPE=Release -DBUILD_TESTS=OFF
# FIXME: you should use the %%cmake macros
cmake --build wabt-build --parallel %{jobs} --target wat2wasm
export WAT2WASM_BIN=$PWD/wabt-build/wat2wasm
# highlights.wasm from the WAT sources (+ checksum repair).
%{_bindir}/node --experimental-strip-types codenomad-build-highlights.mjs vendor-crates/rune-highlights-0.0.1/vendor/highlights.wasm
# wasm-bindgen-cli 0.2.130 from source (bundle-web enforces the
# exact Cargo.lock version).
(cd wasm-bindgen-cli-0.2.130 && cargo build --release --locked --offline -j %{jobs} --bin wasm-bindgen --target-dir "$PWD/../wbindgen-target")
export RUNE_WASM_BINDGEN=$PWD/wbindgen-target/release/wasm-bindgen
# Version stamps baked into the desktop, the web UI and the server.
export CODENOMAD_RUNE_VERSION=%{version}
export CNRS_BUILD_VERSION=%{version}
# Desktop binary. Plain cargo on purpose: upstream ships the
# custom dist profile (opt3 + thin LTO + strip), which
# %%{cargo_build} (release) cannot express.
cargo build --locked --offline --profile dist -j %{jobs} \
  -p codenomad-rune-app --bin codenomad-rune --target-dir $PWD/target
# App WASM + web bundle (bundle-web.mjs asserts an absolute
# CARGO_TARGET_DIR and the wasm inside it).
export CARGO_TARGET_DIR=$PWD/target
cargo build --locked --offline -j %{jobs} --target wasm32-unknown-unknown \
  --profile wasm-dist --no-default-features -p codenomad-rune-app
CODENOMAD_RUNE_MERMAID_GUEST=$PWD/rune-tools/tools/mermaid-wasm \
  %{_bindir}/node scripts/rune/bundle-web.mjs \
  --wasm $CARGO_TARGET_DIR/wasm32-unknown-unknown/wasm-dist/codenomad-rune.wasm \
  --bindgen $RUNE_WASM_BINDGEN --brotli-only-wasm --out target/rune-web
# Standalone server (own workspace/lock; its %%prep-appended .cargo
# config picks the separate vendor-server tree).
(cd packages/server-rs && CARGO_TARGET_DIR="$PWD/../../server-target" cargo build --locked --offline --profile dist -j %{jobs} --bin codenomad-rs --target-dir "$PWD/../../server-target")
# Sanity-check the exact bytes we ship (server + public payload).
%{_bindir}/node scripts/rune/package-server.mjs \
  --server-exe server-target/dist/codenomad-rs \
  --public-dir target/rune-web \
  --out $PWD/server-payload.tar.gz

%install
# Upstream AppDir layout: the desktop finds codenomad-rs strictly beside itself and the server resolves public/ beside itself, so all three live in the bindir.
install -D -m0755 target/dist/codenomad-rune %{buildroot}%{_bindir}/codenomad
install -D -m0755 server-target/dist/codenomad-rs %{buildroot}%{_bindir}/codenomad-rs
cp -a target/rune-web %{buildroot}%{_bindir}/public
# Desktop entry (upstream's AppImage file verbatim) + icons.
install -D -m0644 images/CodeNomad-Icon.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/codenomad.svg
install -D -m0644 images/CodeNomad-Icon.png %{buildroot}%{_datadir}/icons/hicolor/1024x1024/apps/codenomad.png
cat > codenomad.desktop <<'EOF'
[Desktop Entry]
Name=CodeNomad
Exec=codenomad
Icon=codenomad
StartupWMClass=codenomad
Type=Application
Categories=Development;
StartupNotify=true
EOF
install -D -m0644 codenomad.desktop %{buildroot}%{_datadir}/applications/codenomad.desktop

%check
export CARGO_NET_OFFLINE=true
# Upstream CI runs the crate tests headless (dev profile,
# cargo test --locked --workspace); the shipped crate only.
# Threads=2: loaded builders starve the poll loops; upstream #2742 fixture budgets are in-tree.
cargo test --locked --offline -j %{jobs} -p codenomad-rune-app -- --test-threads=2
# Shipped payload shape (sources maps are not part of the bundle).
test -s %{buildroot}%{_bindir}/public/index.html
test -s %{buildroot}%{_bindir}/public/app.js
test -s %{buildroot}%{_bindir}/public/app_bg.wasm.br

%files
%license LICENSE
%doc README.md
%{_bindir}/codenomad
%{_bindir}/codenomad-rs
%{_bindir}/public/
%{_datadir}/applications/codenomad.desktop
%{_datadir}/icons/hicolor/*/apps/codenomad.*

%changelog
