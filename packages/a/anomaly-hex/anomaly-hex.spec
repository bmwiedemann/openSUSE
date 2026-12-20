#
# spec file for package anomaly-hex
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


Name:           anomaly-hex
Version:        3.9.1
Release:        0
Summary:        Local voice dictation
# Legal-Review-Notice: upstream is MIT; the binary statically links the
# vendored Rust dependencies, re-derived on the 3.9.1 vendor.
# - MPL-2.0: symphonia 0.5.5 and its codec/format/metadata siblings
#   (via rodio), opuscule 0.2.2, option-ext 0.2.0 (via dirs).
# - CDLA-Permissive-2.0: webpki-root-certs 1.0.10, Mozilla root data
#   embedded through ureq's TLS stack; no GPL/LGPL/AGPL in the graph.
# - jpeg-encoder 0.6.1 ((MIT OR Apache-2.0) AND IJG) is the only new
#   crate; permissive, so the copyleft set above is unchanged.
# - MPL-2.0 section 3.2 is satisfied: vendor.tar.zst ships in the src.rpm.
# - Speech and OCR models download on first run; none ship here.
License:        MIT AND MPL-2.0 AND CDLA-Permissive-2.0
URL:            https://github.com/anomalyco/hex
Source0:        https://github.com/anomalyco/hex/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
Source2:        %{name}.desktop
Source3:        %{name}.service
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/wasi-cli@0.2.0.wasm -- other-platform: WASI wasm module for wasm32 targets, never read or linked by the Linux build
# Source-Binary-Exception: vendor.tar.zst:vendor/rquickjs-sys-*/vendor/wasi-libc/lib/libc.a -- other-platform: WASI libc static archive for wasm32 targets, never read or linked by the Linux build
# Source-Binary-Exception: anomaly-hex-*.tar.gz:hex-*/site/public/annotate/*.wasm -- other-platform: website WebAssembly assets for the web demo, never read, linked or installed by the Linux RPM build
# Source-Binary-Exception: vendor.tar.zst:vendor/libwebp-sys-0.9.6/vendor/gradle/wrapper/gradle-wrapper.jar -- other-platform: upstream Android Gradle wrapper jar, the Linux build never runs gradle or enters vendor/gradle
# Source-Binary-Exception: vendor.tar.zst:vendor/libwebp-sys-0.9.6/vendor/swig/libwebp.jar -- other-platform: upstream SWIG Java bindings jar, the Linux build never runs Java or installs anything from vendor/swig
# Source-Binary-Exception: vendor.tar.zst:vendor/winapi-*/lib/* -- other-platform: Windows import libraries, never linked on a Linux target
# Source-Binary-Exception: vendor.tar.zst:vendor/windows_*/lib/* -- other-platform: Windows import libraries, never linked on a Linux target
# Source-Binary-Exception: vendor.tar.zst:vendor/psm-*/src/arch/wasm32.o -- other-platform: wasm32 relocatable object psm uses only on wasm32 targets
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/src/rt/* -- other-platform: prebuilt wasm relocatable objects wit-bindgen links only for wasm targets
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading-*/tests/*.dll -- other-platform: Windows test DLLs libloading loads only in its Windows test runs
# Source-Binary-Exception: anomaly-hex-*.tar.gz:hex-*/android/gradle/wrapper/gradle-wrapper.jar* -- other-platform: Android Gradle wrapper jar, the Linux build never enters android/
# Upstream installs /usr/bin/hex; Factory's hex (hexd) already owns that
# path, so the binary ships renamed and provides nothing named hex.
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  memory-constraints
BuildRequires:  openblas-devel
BuildRequires:  pkgconfig
BuildRequires:  shaderc
BuildRequires:  vulkan-headers
BuildRequires:  zstd
BuildRequires:  pkgconfig(SPIRV-Headers)
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(pkgconf)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(xkbcommon)
# Wayland paste and typing helpers, link opening, and the PipeWire
# mute-while-dictating path all shell out; each degrades gracefully.
# Shipped icons need an icon theme present at runtime.
Requires:       hicolor-icon-theme
Recommends:     wireplumber
Recommends:     wl-clipboard
Recommends:     wtype
Recommends:     xdg-utils
ExclusiveArch:  %{rust_tier1_arches}
# riscv64 uncovered by updater/linux.rs TARGET download constants (upstream portability gap).
ExcludeArch:    riscv64

%description
Hex is local-first voice dictation by Anomaly: hold a key, speak, and it
types. Recognition runs on the device, with optional voice commands on
Linux. Speech models download on first run; none ship in this package.

%prep
%autosetup -p1 -a1 -n hex-%{version}
# rune-text includes its default fonts through Rune's workspace root
# (../../../rune/assets), and rune-paint reads ../rune-render shaders;
# point both at the vendored Rune packages instead.
ln -s rune-0.0.1 vendor/rune
ln -s rune-render-0.0.1 vendor/rune-render

%build
# Big-workspace OOM guard: one rustc can peak several GB while -j follows
# cores, not RAM, so cap the job count by available memory.
%limit_build -m 2000
export CARGO_NET_OFFLINE=true
export CARGO_INCREMENTAL=0
# ureq uses the platform TLS and trust roots, never vendored OpenSSL.
export OPENSSL_NO_VENDOR=1
# transcribe-cpp links system BLAS for the host decoder; keep it behind
# the distro OpenBLAS the way Nix does.
export BLA_VENDOR=OpenBLAS
# Portable CPU kernels: ggml must not tune to the build worker's CPU, and
# the distro build keeps system BLAS instead of the release's bundled one.
export TRANSCRIBE_CMAKE_ARGS="-DGGML_NATIVE=OFF -DTRANSCRIBE_USE_SYSTEM_BLAS=ON"
# Upstream's release profile strips the binary; the distro debuginfo
# machinery needs the symbols, so neutralize it for this build.
export CARGO_PROFILE_RELEASE_STRIP=none
%cargo_build

%install
install -Dm755 target/release/hex %{buildroot}%{_bindir}/anomaly-hex
install -Dm644 %{SOURCE2} %{buildroot}%{_datadir}/applications/%{name}.desktop
# Validate early and loudly: a post-build rpmlint complaint without this
# would leave no output to act on, so fail here with the real message.
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
for size in 16 24 32 48 64 128 256 512; do
  install -Dm644 packaging/linux/icons/hicolor/${size}x${size}/apps/anomaly.hex.png \
    %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/anomaly.hex.png
done
install -Dm644 %{SOURCE3} %{buildroot}%{_userunitdir}/%{name}.service

%check
# The suite keeps process-global state (lab switches, a model download in
# flight) while CI runs nextest, which isolates each test in its own
# process, so run it one test at a time like Nix does.
export RUST_TEST_THREADS=1
# Tests write user-data dirs (models, config); keep them in the build dir.
export HOME=%{_builddir}/hex-check-home
mkdir -p $HOME
# cargo test rebuilds everything in the dev profile, so the same
# system-library posture as in the build section applies here too.
export CARGO_NET_OFFLINE=true
export CARGO_INCREMENTAL=0
export OPENSSL_NO_VENDOR=1
export BLA_VENDOR=OpenBLAS
export TRANSCRIBE_CMAKE_ARGS="-DGGML_NATIVE=OFF -DTRANSCRIBE_USE_SYSTEM_BLAS=ON"
# One localhost timing test is skipped: it asserts a round-trip finishes
# in under 2s wall-clock and fails at 2.01-2.06s on loaded shared workers
# (green in three full runs); upstream CI runs it under nextest instead.
%{cargo_test -- --workspace -- --skip desktop::opencode_service::tests::an_answer_before_the_whole_body_is_sent_still_returns}

%files
%license LICENSE
%doc README.md
%{_bindir}/anomaly-hex
%{_datadir}/applications/%{name}.desktop
# brp filelist: current roots have no other owner for hicolor/ itself.
%dir %{_datadir}/icons/hicolor/
%dir %{_datadir}/icons/hicolor/16x16/
%dir %{_datadir}/icons/hicolor/16x16/apps/
%dir %{_datadir}/icons/hicolor/24x24/
%dir %{_datadir}/icons/hicolor/24x24/apps/
%dir %{_datadir}/icons/hicolor/32x32/
%dir %{_datadir}/icons/hicolor/32x32/apps/
%dir %{_datadir}/icons/hicolor/48x48/
%dir %{_datadir}/icons/hicolor/48x48/apps/
%dir %{_datadir}/icons/hicolor/64x64/
%dir %{_datadir}/icons/hicolor/64x64/apps/
%dir %{_datadir}/icons/hicolor/128x128/
%dir %{_datadir}/icons/hicolor/128x128/apps/
%dir %{_datadir}/icons/hicolor/256x256/
%dir %{_datadir}/icons/hicolor/256x256/apps/
%dir %{_datadir}/icons/hicolor/512x512/
%dir %{_datadir}/icons/hicolor/512x512/apps/
%{_datadir}/icons/hicolor/*/apps/anomaly.hex.png
%{_userunitdir}/%{name}.service

%changelog
