#
# spec file for package opencode-desktop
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
# or later.
#
# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

# Ghostty pin (build.rs): zig 0.17.x only; zig0.17 is
# series-scoped, so a floor keeps Factory bumps resolvable.
%global ghostty_commit 83fb95624b
%global ghostty_version_string 1.4.0-main+83fb956
# Cargo profile for the build step; its dir holds the binary
# for the install and check steps, so all use this definition.
%global cargo_profile release-thin
# Zig target triple for libghostty-vt, as build.rs's zig_target() maps
# the Rust target (glibc floor 2.31, -Dcpu=baseline).
%ifarch x86_64
%global zig_target x86_64-linux-gnu.2.31
%endif
%ifarch aarch64
%global zig_target aarch64-linux-gnu.2.31
%endif
Name:           opencode-desktop
Version:        2.7.0
Release:        0
Summary:        Native desktop client for the OpenCode AI coding agent
# Legal-Review-Notice: derived over the shipped vendor closure
# (342 crates), re-derive on every bump (README.SUSE-maint).
# - Alternatives taken (self_cell Apache-2.0, r-efi
#   MIT/Apache-2.0, MIT-0 clauses Apache-2.0): no GPL/LGPL ships.
# - CDLA/IJG/Unicode-3.0 per crate fields; bundled fonts
#   OFL-1.1, icons CC-BY-4.0/Bitstream-Vera (see README).
License:        Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND Bitstream-Vera AND BSD-2-Clause AND BSD-3-Clause AND CC-BY-4.0 AND CC0-1.0 AND CDLA-Permissive-2.0 AND IJG AND ISC AND MIT AND OFL-1.1 AND Unicode-3.0 AND Unlicense AND Zlib
URL:            https://opencode.ai
# packages/desktop subtree repacked, workspace at the top
# (v2.7.0 is a monorepo tag); recipe in README.SUSE-maint.
Source0:        %{name}-%{version}.tar.zst
# Locked cargo closure (cargo_vendor _service, Linux-filtered);
# highlights.wasm stripped; ratex-math.wasm emptied (math
# falls back to source text; see README.SUSE-maint).
Source1:        vendor-cratesio.tar.zst
# Source-Binary-Exception: vendor-cratesio.tar.zst:vendor-cratesio/ring-*/pregenerated/*.o -- other-platform: Windows COFF objects for builds without nasm
# Source-Binary-Exception: vendor-cratesio.tar.zst:vendor-cratesio/aws-lc-sys-*/builder/prebuilt-nasm/*.obj -- other-platform: Windows x86_64 COFF objects, only used when nasm is missing on Windows
# Ghostty at the commit crates/terminal/build.rs pins; built
# with zig and handed to cargo via GHOSTTY_VT_LIB (offline).
Source2:        ghostty-%{ghostty_commit}.tar.zst
# Pre-fetched zig packages (by pinned zon hash) for the offline
# --system zig build; see README.SUSE-maint.
Source3:        ghostty-zig-pkg-%{ghostty_commit}.tar.zst
Source4:        README.SUSE-maint
# Updater would overwrite the rpm-owned executable; the patch
# adds the package-managed gate (OPENCODE_ENABLE_AUTOUPDATE=1 undoes it).
# PATCH-FIX-OPENSUSE opencode-desktop-package-managed-no-updater.patch -- upstream declined it: https://github.com/anomalyco/opencode/pull/75566 closed as not planned (issue https://github.com/anomalyco/opencode/issues/72202); a distro build must not self-update the rpm-owned executable
Patch0:         opencode-desktop-package-managed-no-updater.patch
# C/C++ for bundled SQLite/zstd/libmimalloc-sys; zig per the pin above.
BuildRequires:  cargo-packaging
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  zig0.17 >= 0.17.0
BuildRequires:  zstd
# dlopen'd at run time (invisible to DT_NEEDED): Wayland/XKB/XCB
# are required sessions; Vulkan first, GLES fallback, hence Recommends.
Requires:       libwayland-client.so.0()(64bit)
Requires:       libxcb.so.1()(64bit)
Requires:       libxkbcommon-x11.so.0()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Recommends:     Mesa-libEGL1
Recommends:     Mesa-libGLESv2_2
Recommends:     libvulkan1
# Client for a local or remote server; CLI recommended, not
# required, and unversioned (no lockstep either way).
Recommends:     opencode
# Upstream's terminal/browser build.rs and the zig map above
# support only these two architectures.
ExclusiveArch:  x86_64 aarch64

%description
opencode-desktop is the native Rust desktop client for OpenCode,
the AI coding agent (the `opencode` package). It is a workspace
client: it connects to an opencode server — one it spawns itself
from the system `opencode` binary, one already running, or a
remote one — and provides the graphical session, terminal,
editor and review surfaces on top of it.

This build does not download anything:

* the embedded browser's engine (a CEF sidecar upstream fetches
  at first use) is not configured in this build, so the browser
  pane reports itself unavailable instead of downloading;
* the Office preview engine is not compiled in, so Word, Excel
  and PowerPoint files open as plain (binary) text;
* the in-app updater is disabled: the app is updated with the
  rest of the system through the package manager.

Set OPENCODE_ENABLE_AUTOUPDATE=1 to re-enable the updater.

%prep
%autosetup -p1
cp -a %{SOURCE4} .
# vendor-crates/, not vendor/: the latter holds the patched
# libmimalloc-sys copy [patch.crates-io] points at. The tagged
# service tarball nests the crates under vendor-cratesio/.
mkdir vendor-crates
tar --zstd -xf %{SOURCE1} -C vendor-crates
cp -a vendor-crates/vendor-cratesio/. vendor-crates/
rm -rf vendor-crates/vendor-cratesio vendor-crates/.cargo vendor-crates/Cargo.lock
# Append the vendor source replacements, keeping upstream's
# own .cargo settings (link-order wrapper, bundled SQLite) intact.
# Upstream's file has no trailing newline; terminate its last line.
printf '\n' >> .cargo/config.toml
cat >> .cargo/config.toml <<'EOF'
[source.crates-io]
replace-with = "vendored-sources"

[source."git+https://github.com/anomalyco/psychoscript?rev=8e22e3f360341c831c7483b6fa3589da310fd180"]
git = "https://github.com/anomalyco/psychoscript"
rev = "8e22e3f360341c831c7483b6fa3589da310fd180"
replace-with = "vendored-sources"

[source."git+https://github.com/anomalyco/rune?rev=68bbb641ccfa3d4f0539004b57fbacc8cc7c52cd"]
git = "https://github.com/anomalyco/rune"
rev = "68bbb641ccfa3d4f0539004b57fbacc8cc7c52cd"
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor-crates"
EOF
# The tree pins rust 1.99.1 for rustup users; without rustup the
# file is inert, and Factory's rust is what builds this package.
rm -f rust-toolchain.toml
# Unpack the Ghostty sources and their pre-fetched zig packages
# next to the tree, not in it: the cargo build must not see them.
tar --zstd -xf %{SOURCE2} -C %{_builddir}
mkdir -p zig-pkg
tar --zstd -xf %{SOURCE3} -C zig-pkg --strip-components=1

%build
# Build libghostty-vt.a as build.rs would, but offline via
# --system; GHOSTTY_VT_LIB then keeps zig out of the cargo build.
zigbin=""
for z in zig0.17 zig-0.17 zig; do
  if command -v "$z" >/dev/null 2>&1 && "$z" version 2>/dev/null | grep -q '^0\.17\.'; then
    zigbin="$z"
    break
  fi
done
test -n "$zigbin" || { echo "no zig 0.17.x on PATH" >&2; exit 1; }
top="$PWD"
export ZIG_GLOBAL_CACHE_DIR="$top/.zig-global-cache"
mkdir -p "$ZIG_GLOBAL_CACHE_DIR"
(cd "%{_builddir}/ghostty-%{ghostty_commit}" && "$zigbin" build -Demit-lib-vt=true -Doptimize=ReleaseFast -Dsimd=true \
  -Dtarget=%{zig_target} -Dcpu=baseline \
  -Dversion-string=%{ghostty_version_string} \
  -Dapp-runtime=none -Demit-xcframework=false -Demit-themes=false \
  --prefix "$top/ghostty-out" --cache-dir "$top/.zig-cache-local" \
  --system "$top/zig-pkg")
export GHOSTTY_VT_LIB="$top/ghostty-out/lib/libghostty-vt.a"
# Drop the zig caches from the tree: debugsource would
# otherwise ship them (hidden dirs, duplicated headers).
rm -rf "$top/.zig-cache-local" "$top/.zig-global-cache"
# Channel stays unset: browser source/trust are then empty and
# the pane fail-closed (README). Engine envs forced empty too.
unset OPENCODE_RUNE_BUILD_CHANNEL
export OPENCODE_BROWSER_ENGINE_SOURCE=""
export OPENCODE_BROWSER_ENGINE_TRUST=""
export OPENCODE_BROWSER_CEF_TRUST=""
export OPENCODE_PACKAGE_MANAGED=1
export OPENCODE_RUNE_VERSION=%{version}
export OPENCODE_RUNE_WINDOW_TITLE=OpenCode
export OPENCODE_RUNE_BUNDLE_ID=ai.opencode.desktop
export OPENCODE_RUNE_URL_SCHEME=opencode
export CARGO_HOME="$PWD/.cargo-home"
export CARGO_NET_OFFLINE=true
# Fat-LTO release OOMs OBS aarch64 workers; build upstream's
# release-thin profile instead, with debuginfo line tables so
# the debuginfo/debugsource subpackages are non-empty.
export CARGO_PROFILE_RELEASE_THIN_STRIP=false
export CARGO_PROFILE_RELEASE_THIN_DEBUG=line-tables-only
# No default features drops `office`; the browser pane stays
# compiled in but fail-closed via the empty source/trust above.
# embed-plugins is required by build.rs for release builds
# (it precompiles the built-in plugins; no network fetches).
cargo build --profile %{cargo_profile} --offline --locked -p opencode-desktop \
  --no-default-features --features "knobs perf-monitor stories embed-plugins"

%check
# Upstream package-linux.sh's two probes on the staged binary.
target/%{cargo_profile}/opencode-desktop --version | grep -q '%{version}'
target/%{cargo_profile}/opencode-desktop --unwind-check

%install
install -D -m0755 target/%{cargo_profile}/opencode-desktop %{buildroot}%{_bindir}/opencode-desktop
for size in 16 22 24 32 48 64 128 256; do
  install -D -m0644 "apps/desktop/assets/icon-prod/linux/${size}.png" \
    "%{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/opencode-desktop.png"
done
install -D -m0644 apps/desktop/assets/icon-prod/art-512.png \
  "%{buildroot}%{_datadir}/icons/hicolor/512x512/apps/opencode-desktop.png"
mkdir -p %{buildroot}%{_datadir}/applications
cat > %{buildroot}%{_datadir}/applications/opencode-desktop.desktop <<'EOF'
[Desktop Entry]
Type=Application
Name=OpenCode
GenericName=AI Coding Agent
Comment=Native desktop client for OpenCode
Exec=%{_bindir}/opencode-desktop %%u
Icon=opencode-desktop
Terminal=false
StartupWMClass=ai.opencode.desktop
Categories=Development;
MimeType=x-scheme-handler/opencode;
EOF


%files
%license LICENSE
%doc README.SUSE-maint THIRD_PARTY_NOTICES.md
%{_bindir}/opencode-desktop
%{_datadir}/applications/opencode-desktop.desktop
%{_datadir}/icons/hicolor/*/apps/opencode-desktop.png

%changelog
