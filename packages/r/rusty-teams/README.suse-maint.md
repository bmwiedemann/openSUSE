# rusty-teams — openSUSE packaging notes

Source0 is a **repacked** upstream v0.12.0
(ce8c7e897dfea9b9b1c6b3e8fb5dd9d44e1d3d6b,
github.com/danieldaeschle/rusty-teams@master, MIT).

## What was removed from the tarball

The upstream calling stack cannot be built in OBS:
`vendor/webrtc-sys/build.rs` downloads a prebuilt libwebrtc
(`download_webrtc()`, LK_CUSTOM_WEBRTC zip) at build time, and
there is no system libwebrtc to link against. The repack therefore
removes, relative to the upstream v0.12.0 tree:

- `crates/calling/` — the real calling implementation, including
  `assets/modnet_webcam_portrait_matting.onnx` and
  `assets/selfie_segmentation_landscape.onnx`;
- `vendor/webrtc-sys/`, `vendor/webrtc-sys-build/`,
  `vendor/libwebrtc/`, `vendor/nokhwa/`, `vendor/nokhwa-core/`,
  `vendor/nokhwa-bindings-linux/`, `vendor/nokhwa-bindings-macos/`,
  `vendor/nokhwa-bindings-windows/`;
- `vendor/deep_filter/` — including
  `models/DeepFilterNet3_onnx.tar.gz`;
- `spikes/` (workspace-excluded prototypes; absent in v0.12.0),
  `tools/` (the ONNX-runtime DLL side tool) and
  `.github/scripts/flake_webrtc*`.

Also in the repack: the `[patch.crates-io]` entries for the removed
vendored crates are dropped from the root `Cargo.toml`; the x86_64
clang/mold linker stanza is removed from `.cargo/config.toml`
(the distro default linker is used); and `Cargo.lock` is pruned to
the chat closure — packages reachable without the calling stack
were removed, no retained crate changed version (99 packages
removed, including libwebrtc, webrtc-sys, nokhwa, ort, tract-onnx
via ndarray consumers, deep_filter and realfft).

## What the patch does

`rusty-teams-0.9.0-calling-excision.patch` (Patch0, filename kept
from the 0.9.0 packaging) applies on top of the repack and:

- adds a stub `crates/calling` crate: the pure data types and
  channel contracts the rest of the workspace uses are kept
  (signaling, roster, control channel, meeting parsing), while
  every media entry point is a no-op — device/camera enumeration
  returns empty lists, capture fails, background blur is a no-op,
  the Linux VA-API probe entry points report failure/no-op, and
  the call engine ends every outgoing call immediately with a
  "Calling is not available in this chat-only build" notice;
- unbundles rusqlite (`features = ["bundled"]` dropped in the root
  `Cargo.toml`) so the system sqlite3 is used
  (`BuildRequires: pkgconfig(sqlite3)`).

No application code outside `crates/calling` is modified (the
root `Cargo.toml` rusqlite unbundle above aside).

## Vendoring

`vendor.tar.zst` was generated with the `cargo_vendor` service
(`update=false`, `filter=true`) against the patched tree — apply
Patch0 to the extracted sources before re-vendoring; the service
does not apply patches itself. The seven remaining
`[patch.crates-io]` path forks (gpui-base, gpui-component,
gpui-pre, gpui-pre-wgpu, gpui-pre-linux, gpui-pre-macos,
xim-ctext) stay in
`Source0` under `vendor/`; `cargo vendor` does not copy path-patched
crates, and the build resolves them from there.
