#
# spec file for package openai-codex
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


Name:           openai-codex
Version:        0.180.0
Release:        0
Summary:        OpenAI Codex coding agent for the terminal
# Legal-Review-Notice: upstream codex is Apache-2.0. Everything after that
# covers the Rust crates statically linked into the shipped
# %%{_bindir}/codex binary, enumerated with
#   cargo tree --offline -p codex-cli -e normal,no-proc-macro
# against the vendored tree (895 crates on aarch64: 754 third-party vendored
# deps plus 141 first-party codex workspace members, which are Apache-2.0
# like upstream. Every one declares a licence, none is missing; only the
# third-party count is a licence signal, the workspace one moves whenever
# upstream adds a crate). Electing Apache-2.0 where it is offered and MIT
# otherwise, the aarch64 tally is Apache-2.0 521, MIT 179,
# Unicode-3.0 20, MPL-2.0 12, ISC 9, BSD-3-Clause 9, Zlib 5, BSD-2-Clause 1,
# CC0-1.0 1, CDLA-Permissive-2.0 1 (aws-lc-sys itemised below, so it is not
# in the tally). A crate with an AND expression counts once under every
# licence it obliges, so these slots sum to 758 across 753 crates, not 754.
# 0.159.3 re-vendored no crate at all - the vendor tree is byte-identical to
# 0.159.2's and 0.158.0's - so the tag above is unchanged by that bump.
# 0.160.0 moved exactly one crate, h2 0.4.16 -> 0.4.19 (MIT either way), so
# the tally above is re-derived rather than carried and reproduces exactly.
# 0.160.1 moves no crate at all - Cargo.lock is byte-identical to 0.160.0's
# and the only source delta is first-party codex code (Apache-2.0) - so the
# tag above is unchanged by that bump.
# 0.161.0 moves process-wrap 9.0.1 -> 10.0.0 (Apache-2.0 OR MIT) and
# rmcp 3.2.0 -> 3.3.0 (Apache-2.0), and adds file-id 0.2.3 (MIT OR
# Apache-2.0): all elect Apache-2.0, so the tag above is unchanged by
# that bump. codex-windows-sandbox-test-support is new in the lock
# but is test-only and is not linked into codex-cli.
# 0.162.0 moves age 0.11.2 -> 0.12.1 (MIT OR Apache-2.0, adding hpke
# 0.12.0 onto the already-locked p256/ml-kem), fluent 0.16.1/0.15.3/0.11.1 ->
# 0.17.0/0.16.0/0.12.0 and i18n-embed 0.15.4/0.9.4 -> 0.16.0/0.10.1
# (Apache-2.0-or-MIT/MIT), and proc-macro-error2/attr2 -> error3/attr3
# (MIT OR Apache-2.0, proc-macro-only, not linked); base64 0.21.7,
# rustc-hash 1.1.0 and self_cell 0.10.3 drop out of the lock. Re-derived
# with the same scope the set is unchanged, so the tag above is unchanged
# by that bump. codex-cloud-client is new in the lock but is not linked
# into codex-cli.
# 0.162.1 moves no crate at all - Cargo.lock is byte-identical to 0.162.0's
# and the only source delta is first-party codex code (Apache-2.0) - so the
# tag above is unchanged by that bump.
# This re-vendor (no upstream bump) moves gix 0.81.0 -> 0.88.0 with its
# lockstep gix-* siblings so the lock reaches the fixed gix-pack 0.75.0
# (boo#1285151), plus knock-ons (fastrand, jiff, autocfg, memmap2,
# faster-hex, quick-xml 0.41.0 alongside 0.39.4). Re-derived with the same
# scope the set is unchanged: 760 third-party crates in the codex-cli
# closure (759 tallied, aws-lc-sys itemised separately as before) -
# Apache-2.0 526, MIT 181, Unicode-3.0 20, MPL-2.0 12, ISC 9,
# BSD-3-Clause 9, Zlib 5, BSD-2-Clause 1, CC0-1.0 1,
# CDLA-Permissive-2.0 1 - so the tag above is unchanged by this re-vendor.
# 0.163.0 moves quinn-proto 0.11.15 -> 0.11.18 (MIT OR Apache-2.0) and
# rmcp 3.3.0 -> 3.5.1 (Apache-2.0), adds linkify 0.11.0 and rand_pcg
# 0.10.2 (both MIT OR Apache-2.0), and drops the codex-shell-escalation
# workspace member; the gix 0.88.0 carry-forward keeps gix-pack at
# 0.75.0 (upstream still ships 0.81.0/0.68.0). Re-derived with the same
# scope the set is unchanged: 762 third-party crates in the codex-cli
# closure (761 tallied, aws-lc-sys itemised separately as before) -
# Apache-2.0 528, MIT 181, Unicode-3.0 20, MPL-2.0 12, ISC 9,
# BSD-3-Clause 9, Zlib 5, BSD-2-Clause 1, CC0-1.0 1,
# CDLA-Permissive-2.0 1 - so the tag above is unchanged by this bump.
# 0.164.0 re-derives with the same scope for a bigger vendor tree: 775
# third-party crates in the codex-cli closure (774 tallied, aws-lc-sys
# itemised separately as before) - Apache-2.0 542, MIT 178,
# Unicode-3.0 20, MPL-2.0 12, ISC 9, BSD-3-Clause 9, Zlib 5,
# BSD-2-Clause 1, CC0-1.0 1, CDLA-Permissive-2.0 1, bzip2-1.0.6 1.
# The newcomer is libbz2-rs-sys 0.2.5 ("bzip2-1.0.6"): upstream moves zip
# 2.4.2 -> 9.0.0 and selects its bzip2-rs feature, which enables both the
# bzip2-sys backend (system lib, see %%install) and bzip2's own default
# backend, so the pure-Rust libbz2 code links in too and the tag gains
# bzip2-1.0.6. constant_time_eq and dunce ("CC0-1.0 OR MIT-0 OR
# Apache-2.0") elect Apache-2.0. Upstream's own gix move (0.81.0 ->
# 0.89.0, gix-pack 0.68.0 -> 0.76.0) retires the boo#1285151 backport:
# codex-bump-gix-0.88.patch and codex-gix-error-anyhow.patch are dropped.
# - Re-vendor (no upstream bump): zip 9.0.0 -> 9.0.5 (boo#1287915).
# - Knock-ons: lzma-rust2 0.21.0 -> 0.22.0, constant_time_eq gains 0.6.1,
#   zstd 0.13.3 -> 0.14.3.
# - zstd-safe 7.2.4 -> 8.2.0, zstd-sys unified on 2.1.2 (system libzstd for
#   both closures, verified by the %install DT_NEEDED assertion).
# - Re-derived scope: 777 third-party crates (776 tallied, aws-lc-sys
#   itemised separately as before).
# - Tally: Apache-2.0 542, MIT 178, Unicode-3.0 20, MPL-2.0 12, ISC 9,
#   BSD-3-Clause 12, Zlib 5, BSD-2-Clause 1, CC0-1.0 1.
# - Tally: CDLA-Permissive-2.0 1, bzip2-1.0.6 1; License: tag unchanged.
#  - self_cell 1.2.2 is "Apache-2.0 OR GPL-2.0-only" and is the ONLY crate
#    anywhere in the graph offering GPL. Apache-2.0 is elected, so this
#    package carries no GPL obligation; please do not re-derive it as GPL.
#  - MPL-2.0 is unavoidable and comes from nucleo, nucleo-matcher, option-ext
#    and the nine symphonia-* crates. MPL-2.0 section 3.2 source availability
#    is satisfied by vendor.tar.zst, which ships in the src.rpm.
#  - CC0-1.0 is notify, CDLA-Permissive-2.0 is webpki-roots, and Unicode-3.0
#    is forced by the icu/zerovec family. unicode-ident's "AND Unicode-3.0"
#    is proc-macro-only and is not linked into the binary.
#  - Unicode-DFS-2016 (finl_unicode, wezterm-bidi) and WTFPL (terminfo) are
#    present in vendor.tar.zst but are NOT linked: they are reachable only
#    through ratatui's optional "termina"/"termwiz" backends, and the
#    workspace builds ratatui with default-features = false and only the
#    "crossterm", "layout-cache" and "underline-color" features.
#  - The v8 crate and the bundled bubblewrap C sources are removed before the
#    build and are not shipped (see %%prep and the patches).
#  - aws-lc-sys carries the most complex expression in the tree,
#    "ISC AND (Apache-2.0 OR ISC) AND Apache-2.0 AND MIT AND BSD-3-Clause AND
#    (Apache-2.0 OR ISC OR MIT) AND (Apache-2.0 OR ISC OR MIT-0)". Electing
#    Apache-2.0 in each OR leaves ISC, Apache-2.0, MIT and BSD-3-Clause, all of
#    which the tag already carries. aws-lc is the only third-party C *library*
#    still compiled into the binary (Provides: bundled(aws-lc) below; ring and
#    blake3 also build C/asm of their own, but neither is a packaged system
#    library, so neither is owed a bundled() line); bzip2, libzstd,
#    oniguruma and sqlite now come from the distribution, so the C sources the
#    matching -sys crates carry - bzip2's own licence, SQLite's public domain,
#    oniguruma's BSD-2-Clause and zstd's BSD-3-Clause-or-GPL-2.0 dual - are
#    shipped in the src.rpm inside vendor.tar.zst but linked into nothing, and
#    place no obligation on the binary package. The Rust glue crates are still
#    linked, so the tally above and the License: tag are unchanged by that.
#  - matchit (MIT AND BSD-3-Clause), encoding_rs, ring and aws-lc-rs similarly
#    keep ISC / BSD-3-Clause in the tag even when Apache-2.0 is elected as the
#    crate's primary licence.
# - 0.171.0: 796 crates (795 tallied) - Apache 556, MIT 180, 0BSD 2
#   for managed/smoltcp via linux-sandbox; tag gains 0BSD.
# - MPL-2.0 still 12, self_cell elects Apache, aws-lc-sys 0.45.0.
# - 0.172.0: 802 third-party crates in the codex-cli closure (801
#   tallied, aws-lc-sys itemised separately as before).
# - New electors are all Apache-2.0 (ureq 3.3.0 chain via mxc-sdk
#   1.1.0, second der/pem-rfc7468 copies): tag unchanged by this bump.
# - Newly linked webpki-root-certs is CDLA-Permissive-2.0, already
#   carried; gix-commitgraph stays 0.41.0 (boo#1290404 still open).
# - 0.173.0: 803 third-party crates in the codex-cli closure (802
#   tallied, aws-lc-sys itemised separately as before).
# - Tally Apache-2.0 561, MIT 181, Unicode-3.0 20, MPL-2.0 12, ISC 7,
#   BSD-3-Clause 9, Zlib 5, 0BSD 2, rest as before: tag unchanged.
# - v8/bindgen/protoc/diplomat strays stay out via Patch0; gix 0.90.0
#   carry-forward keeps commitgraph 0.42.0 (boo#1290404 fixed).
# - 0.175.0: 813 third-party crates in the codex-cli closure (812
#   tallied, aws-lc-sys itemised separately as before).
# - Tally Apache-2.0 570, MIT 183, Unicode-3.0 20, MPL-2.0 12, ISC 9,
#   BSD-3-Clause 12, Zlib 5, 0BSD 2, rest as before: tag unchanged.
# - gix 0.90.0 carry-forward keeps commitgraph 0.42.0 (boo#1290404).
# - 0.176.0: 805 third-party crates in the codex-cli closure (804
#   tallied, aws-lc-sys itemised separately as before).
# - Upstream moves zip 9.0.5 -> 9.9.0, zstd-sys 2.1.2 -> 2.2.0 and
#   webrtc 0.20.3 -> 0.21.2; new are emojis 0.9.1 and phf 0.13.1.
# - Tally (Apache-2.0, else MIT): Apache-2.0 565, MIT 180, Unicode-3.0 21,
#   MPL-2.0 10, ISC 9, BSD-3-Clause 12, Zlib 5, BSD-2-Clause 2.
# - Tally continued: 0BSD 2, CC0-1.0 1, CDLA-Permissive-2.0 2,
#   bzip2-1.0.6 1.
# - No new obligations: BSD-2-Clause (zstd-sys 2.2.0) and Unicode-3.0
#   (emojis 0.9.1) are both already carried; tag unchanged.
# - gix 0.90.0 carry-forward keeps commitgraph 0.42.0 (boo#1290404).
# - 0.177.4: Cargo.lock byte-identical to 0.177.3's, vendor.tar.zst
#   reused unchanged; tally and obligations unchanged, tag unchanged.
# - gix 0.90.0 carry-forward keeps commitgraph 0.42.0 (boo#1290404).
# - 0.177.3: 817 third-party crates in the closure (816 tallied,
#   aws-lc-sys itemised as before); set identical to 0.176.0's.
# - The higher headline corrects the 0.176.0 count, whose tree
#   parse dropped the 12 git-source lines (now parsed).
# - Tally (Apache-2.0, else MIT): Apache 572, MIT 185, Unicode 21,
#   MPL 12, ISC 9, BSD-3 12, Zlib 5, BSD-2 2, 0BSD 2, CC0 1.
# - Tally continued: CDLA-Permissive-2.0 2, bzip2-1.0.6 1; no new
#   obligations, tag unchanged.
# - gix 0.90.0 carry-forward keeps commitgraph 0.42.0 (boo#1290404).
# - 0.178.0: 821 third-party crates in the codex-cli closure (820
#   tallied, aws-lc-sys itemised as before).
# - Tally (Apache-2.0, else MIT): Apache-2.0 572, MIT 191.
# - Tally continued: Unicode-3.0 21, MPL-2.0 12, ISC 9.
# - Tally continued: BSD-3-Clause 12, Zlib 5, BSD-2-Clause 2.
# - Tally continued: 0BSD 2, CC0-1.0 1, CDLA-Permissive-2.0 2.
# - Tally continued: bzip2-1.0.6 1; no new obligations, tag unchanged.
# - Newly linked alongside the older copies: jiff 1.0.3 and
#   jiff-core 1.0.2 (Unlicense OR MIT, elect MIT), nix 0.32.0 (MIT).
# - aws-smithy-schema 0.1.0 is Apache-2.0, as is the rest of the
#   aws-sdk churn (config 1.8.13, runtime 1.6.0, smithy-types 1.9.0).
# - rmcp 3.6.0 -> 3.12.1 and process-wrap 10.0.0 -> 11.0.0 are
#   Apache-2.0 either way.
# - Upstream moves gix 0.89.0 -> 0.90.0 (gix-commitgraph 0.42.0),
#   retiring codex-bump-gix-0.90.patch (boo#1290404 stays fixed).
# - gix-pack stays 0.77.0 (boo#1285151 stays fixed) and zip stays
#   9.9.0 (boo#1287915 stays fixed).
# - 0.179.0: 820 third-party crates in the codex-cli closure
#   (819 tallied, aws-lc-sys itemised as before).
# - Tally: Apache-2.0 571, MIT 191, rest as the 0.178.0 tally.
# - landlock 0.4.4 (MIT OR Apache-2.0) drops out as upstream
#   removes unused Landlock enforcement; tag unchanged.
# - rmcp 3.12.1 -> 3.14.0 (git source) is Apache-2.0 either way.
# - gix-pack stays 0.77.0 (boo#1285151 stays fixed) and zip stays
#   9.9.0 (boo#1287915 stays fixed).
# - rama-net fingerprint (FoxIO-1.1/GPL-3.0-only) is not shipped:
#   removed from vendor.tar.zst, declaration dropped in %%prep (boo#1296803).
# - 0.180.0: 820 third-party crates in the codex-cli closure
#   (819 tallied, aws-lc-sys itemised as before).
# - Tally: Apache-2.0 571, MIT 188, rest as 0.179.0; tag unchanged.
# - sqlx 0.9.0 -> 0.9.1 (MIT OR Apache-2.0) and mxc-sdk 1.1.0 ->
#   1.2.0 (MIT) keep their licences; new obligations: none.
# - rama-net fingerprint remains removed from vendor.tar.zst,
#   declaration dropped in %%prep.
License:        Apache-2.0 AND MIT AND Unicode-3.0 AND MPL-2.0 AND ISC AND BSD-3-Clause AND Zlib AND BSD-2-Clause AND CC0-1.0 AND CDLA-Permissive-2.0 AND bzip2-1.0.6 AND 0BSD
URL:            https://github.com/openai/codex
Source0:        https://github.com/openai/codex/archive/refs/tags/rust-v%{version}.tar.gz#/codex-rust-v%{version}.tar.gz
Source1:        vendor.tar.zst
# Test-only fixtures the scan flags are declared below; none is built,
# linked, loaded or shipped on Linux. The rest is unbundled (cargo_vendor
# filter=true) or stripped at repack with checksums dropped.
# Source-Binary-Exception: vendor.tar.zst:vendor/libloading-*/tests/*.dll -- test-data: fixtures loaded only by libloading's Windows-only tests, never on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/flate2-*/tests/corrupt-gz-file.bin -- test-data: gzip decode-error fixture read by flate2's corrupt-file tests, never executed
# Source-Binary-Exception: vendor.tar.zst:vendor/aws-lc-sys-*/builder/prebuilt-nasm/* -- other-platform: Windows objects for builds without nasm
# Source-Binary-Exception: vendor.tar.zst:vendor/ring-*/pregenerated/* -- other-platform: Windows objects for builds without nasm
# Source-Binary-Exception: vendor.tar.zst:vendor/windows_*_gnu-*/lib/* -- other-platform: Windows import libraries for GNU targets, unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/mxc-sdk-*/build/wslc_common/*.nupkg -- other-platform: Windows WSL NuGet fallback, unused on Linux
# Source-Binary-Exception: vendor.tar.zst:vendor/async-compression-*/tests/artifacts/*.zst -- test-data: dictionary-compressed fixtures read by async-compression decode tests, never executed
# Source-Binary-Exception: vendor.tar.zst:vendor/mxc-sdk-*/resources/telemetry-component/* -- other-platform: Windows telemetry DLLs for ARM64/x64, unused on Linux
# PATCH-FIX-OPENSUSE codex-drop-v8-code-mode.patch mpluskal@suse.com -- drop the workspace members whose v8 dependency downloads a prebuilt library at build time
Patch0:         codex-drop-v8-code-mode.patch
# PATCH-FIX-OPENSUSE codex-no-startup-update-check.patch mpluskal@suse.com -- distribution policy: do not probe github.com for updates on startup
Patch1:         codex-no-startup-update-check.patch
# PATCH-FIX-OPENSUSE codex-system-libzstd.patch mpluskal@suse.com -- link zstd-sys against the system libzstd instead of its bundled copy
Patch2:         codex-system-libzstd.patch
# PATCH-FIX-OPENSUSE codex-disable-daemon-auto-update.patch mpluskal@suse.com -- distribution policy: the managed daemon must not replace the packaged binary with an upstream download
Patch3:         codex-disable-daemon-auto-update.patch
BuildRequires:  cargo
BuildRequires:  cargo-packaging >= 1.2.0
BuildRequires:  cmake
BuildRequires:  gcc-c++
# %%limit_build: cap parallel rustc jobs by available memory (see %%build)
BuildRequires:  memory-constraints
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.99
BuildRequires:  zstd
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libzstd)
# onig_sys builds without its "generate" feature here, so its pre-generated
# bindings need the 6.9.3 API; libsqlite3-sys asks pkg-config for 3.34.1.
BuildRequires:  pkgconfig(oniguruma) >= 6.9.3
BuildRequires:  pkgconfig(openssl)
# code-mode-protocol's build script shells out to protoc (Patch0 drops its
# vendored prebuilt protoc); the compiler comes from this package.
BuildRequires:  pkgconfig(protobuf)
BuildRequires:  pkgconfig(sqlite3) >= 3.34.1
# The Linux sandbox launcher looks up bwrap in PATH and panics when it is
# absent, so this is a hard requirement rather than a recommendation.
Requires:       bubblewrap
# codex reads and writes the working tree through git.
Requires:       git-core
# Used for the built-in code search when present.
Recommends:     ripgrep
# aws-lc-sys, reached through rama-tls-rustls, compiles and statically links
# its own aws-lc and offers no switch to use a system library. bzip2-sys,
# zstd-sys, onig_sys and libsqlite3-sys no longer compile theirs (see the
# pkgconfig() BuildRequires above, Patch2, the exports in %%build/%%check and
# the DT_NEEDED assertion in %%install); those C sources stay inside
# vendor.tar.zst, hence in the src.rpm, but end up in no binary package and so
# get no bundled() Provides.
Provides:       bundled(aws-lc) = 5.7.0
ExclusiveArch:  %{rust_tier1_arches}

%description
Codex is OpenAI's coding agent for the terminal. It runs an interactive TUI
that pairs with the Codex models to read, edit and reason about the code in
the current working directory, run shell commands inside a sandbox and drive
common developer workflows from the command line.

The %{_bindir}/codex binary is a multicall executable: the helper programs
(apply_patch, codex-linux-sandbox, codex-execve-wrapper) are dispatched from
argv[0], and the remaining tools are subcommands (exec, mcp,
app-server, execpolicy, sandbox, responses-api-proxy, completion, doctor,
agents, queue).

%package bash-completion
Summary:        Bash completion for codex
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command line completion support for codex.

%package fish-completion
Summary:        Fish completion for codex
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
Fish command line completion support for codex.

%package zsh-completion
Summary:        Zsh completion for codex
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
Zsh command line completion support for codex.

%prep
%autosetup -p1 -n codex-rust-v%{version}
# Upstream pins an exact toolchain via rustup; drop it so the distribution
# rust/cargo is used instead of trying to invoke rustup at build time.
rm -f codex-rs/rust-toolchain.toml
# codex-rs/vendor holds a complete bubblewrap 0.11.2 C source tree that the
# bwrap crate's build script would compile and bundle. Drop it and use the
# system bubblewrap instead (see CODEX_SKIP_BWRAP_BUILD in %%build and
# Requires: bubblewrap).
rm -rf codex-rs/vendor
tar -xf %{SOURCE1} -C codex-rs
# Removed from the workspace by Patch0 because they pull in the v8 crate,
# whose build script downloads a prebuilt library from the network.
rm -rf codex-rs/v8-poc codex-rs/code-mode-runtime codex-rs/code-mode-host
# Drop the unused rama-net fingerprint module (FoxIO-1.1 ja4/http.rs and
# GPL-3.0-only peet/tls.rs; nothing uses rama_net::fingerprint) - boo#1296803.
grep -q '^pub mod fingerprint;$' codex-rs/vendor/rama-net-0.3.0-alpha.4/src/lib.rs || { echo "rama-net fingerprint declaration not found" >&2; exit 1; }
sed -i '/^#\[cfg(any(feature = "tls", feature = "http"))\]$/,+2d' codex-rs/vendor/rama-net-0.3.0-alpha.4/src/lib.rs
rm -rf codex-rs/vendor/rama-net-0.3.0-alpha.4/src/fingerprint
perl -i -pe 's/"files":\{[^}]*\}/"files":{}/' codex-rs/vendor/rama-net-0.3.0-alpha.4/.cargo-checksum.json
grep -q '"files":{}' codex-rs/vendor/rama-net-0.3.0-alpha.4/.cargo-checksum.json || { echo "could not clear rama-net checksums" >&2; exit 1; }

%build
# %%cargo_build otherwise fans out one job per CPU, which OOM-kills the build
# on many-core workers. Cap the job count by available memory (paired with
# _constraints). %%limit_build counts swap, so the 16 GB x86_64 worker that
# OOM-killed 0.157.0 (devel:tools srcmd5 76da4e11, 2026-09-25) had 20.5 GB to
# spend, and -m 4000 gave it -j4. 12000 is the smallest value that still
# gives such a worker -j1: codex-tui peaks at 16 GB and the final codex link
# at 19 GB, the peak of the whole build, so even two of them do not fit in
# 20.5 GB and at -j2 cargo guarantees a live sibling. Not the 19000 that
# 19 GB peak suggests - it is one crate out of 850, and charging it to
# every job would serialise a 4-core worker. _constraints asks for 32 G
# instead, where 12000 gives -j3. That same srcmd5 built fine on a 32 GB
# aarch64 worker: the limit was worker size, not the sources. Do not lower
# this again without re-measuring those two peaks.
%limit_build -m 12000
# Belt and braces: the bwrap crate is not in codex-cli's dependency graph, but
# should it ever become one, this keeps its build script from compiling and
# bundling a private bubblewrap. The sandbox launcher looks up the system bwrap
# on PATH first (codex-rs/linux-sandbox/src/launcher.rs).
export CODEX_SKIP_BWRAP_BUILD=1
# Use the system oniguruma and sqlite instead of the copies onig_sys and
# libsqlite3-sys would otherwise compile in. Neither can be switched off from
# the workspace manifest: onig_sys has no feature for it at all, and
# libsqlite3-sys gets "bundled" from sqlx's sqlite-bundled, whose only upstream
# opt-out (sqlite-unbundled) pulls in bindgen, which is not vendored (the
# lockfile reaches it only through the v8 crate Patch0 removes, and
# vendor.tar.zst carries neither bindgen nor clang-sys), so it cannot be used in
# an offline build. Both build scripts check these env vars first. %%check
# repeats them because both declare rerun-if-env-changed; %%install asserts the
# result on the linked binary.
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export RUSTONIG_SYSTEM_LIBONIG=1
# Upstream's release profile uses thin LTO. Combined with the -C debuginfo=2
# the distribution adds (so find-debuginfo.sh can split out -debuginfo), the
# single LTO rustc peaks at 43 GB RSS here - far beyond what any OBS worker
# offers (chromium, the largest package in Factory, asks for 14 GB). Turning
# LTO off keeps the peak inside a realistic _constraints request; it costs some
# binary size and a little run-time performance.
export CARGO_PROFILE_RELEASE_LTO=off
# Upstream's codegen-units = 4 leaves the final crate as one 33-minute, ~18 GB
# rustc even with LTO off. Cargo's own release default splits it four ways,
# which parallelises that step and brings the peak down to what _constraints
# asks for.
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
# code-mode-protocol's build script needs the system protoc (Patch0);
# protobuf-devel provides %%{_bindir}/protoc (see the pkgconfig() BR above).
export PROTOC=%{_bindir}/protoc
cd codex-rs
# Only codex-cli is built: a workspace-wide build would also pull the v8
# crate through the code-mode members, which cannot be built offline.
# NOTE for spec-cleaner: this and the cargo test invocation in %check keep
# their arguments after a double dash, which rpm drops before passing on.
%cargo_build -- -p codex-cli --bin codex

%install
# Where the binary lands depends on the cargo-packaging version: recent ones
# point CARGO_TARGET_DIR at the top of the build tree, older ones leave cargo
# to use the workspace directory. Accept either rather than guessing.
targetdir=
for d in target codex-rs/target; do
    if test -x "$d/release/codex"; then
        targetdir="$d"
        break
    fi
done
if test -z "$targetdir"; then
    echo "cannot find the built codex binary" >&2
    exit 1
fi
# The daemon (daemon_auto_start, on by default) needs a complete Codex package:
# codex-package.json beside bin/, codex-resources/ and codex-path/ (see
# scripts/codex_package/layout.py, app-server-daemon/src/prepare_install.rs).
# rg and bwrap must be real files inside it, so they wrap the system binaries;
# codex-code-mode-host is not built (Patch0 drops v8) but the layout requires it.
pkgdir=%{_libexecdir}/codex
install -D -m 0755 "$targetdir/release/codex" %{buildroot}$pkgdir/bin/codex
install -d %{buildroot}$pkgdir/codex-resources %{buildroot}$pkgdir/codex-path
printf '#!/bin/sh\necho "codex-code-mode-host is not built in this package" >&2\nexit 1\n' > %{buildroot}$pkgdir/bin/codex-code-mode-host
printf '#!/bin/sh\nexec %{_bindir}/bwrap "$@"\n' > %{buildroot}$pkgdir/codex-resources/bwrap
printf '#!/bin/sh\nexec %{_bindir}/rg "$@"\n' > %{buildroot}$pkgdir/codex-path/rg
chmod 0755 %{buildroot}$pkgdir/bin/codex-code-mode-host %{buildroot}$pkgdir/codex-resources/bwrap %{buildroot}$pkgdir/codex-path/rg
# The target must equal the daemon's platform_target(): the compiler's host triple.
target=$(rustc -vV | sed -n 's/^host: //p')
cat > %{buildroot}$pkgdir/codex-package.json <<EOF
{
  "layoutVersion": 1,
  "version": "%{version}",
  "target": "$target",
  "variant": "codex",
  "entrypoint": "bin/codex",
  "resourcesDir": "codex-resources",
  "pathDir": "codex-path"
}
EOF
install -d %{buildroot}%{_bindir}
ln -s ../libexec/codex/bin/codex %{buildroot}%{_bindir}/codex

# The unbundling is silent when it regresses: bzip2-sys falls back to its own
# copy when pkg-config fails, and the two env vars in %%build are easy to lose.
# Fail the build instead.
for lib in libbz2.so libzstd.so libonig.so libsqlite3.so; do
    readelf -d %{buildroot}$pkgdir/bin/codex | grep -q "NEEDED.*$lib" || {
        echo "ERROR: $lib is not a DT_NEEDED of codex - it got bundled again" >&2
        exit 1
    }
done

install -d %{buildroot}%{_datadir}/bash-completion/completions
install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
install -d %{buildroot}%{_datadir}/zsh/site-functions
# Generate the completions from the build tree, NOT from the copy already in
# %%{buildroot}: codex is a multicall binary that re-execs itself, and the
# short-lived child keeps the executable open, so find-debuginfo can lose the
# race and abort with "Failed to open input file ...: Text file busy".
"$targetdir/release/codex" completion bash > %{buildroot}%{_datadir}/bash-completion/completions/codex
"$targetdir/release/codex" completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/codex.fish
"$targetdir/release/codex" completion zsh  > %{buildroot}%{_datadir}/zsh/site-functions/_codex

%check
# Same as %%build: both build scripts declare rerun-if-env-changed, so without
# these the test profile would rebuild them with the library bundled.
export LIBSQLITE3_SYS_USE_PKG_CONFIG=1
export RUSTONIG_SYSTEM_LIBONIG=1
# code-mode-protocol is outside the %%check allowlist today, but exporting
# PROTOC here too keeps the suite green if the allowlist ever grows to
# cover a crate that reaches it (same system protoc as %%build).
export PROTOC=%{_bindir}/protoc
# %%limit_build reaches %%build alone: it sets _threads inside that section's
# shell, so %%check expands %%{?_smp_mflags} back to -j$(nproc) and links the
# test harnesses with every core - 33 GB measured at -j32, on top of what
# %%build already peaked at. Cap this section too.
%global _smp_mflags -j2
cd codex-rs
# Deliberately an allowlist rather than --workspace. --workspace cannot be used
# at all: it reaches the members Patch0 removes. Beyond that the choice is one
# of build cost - compiling the test harnesses of core, tui and app-server (the
# three largest crates) roughly doubles a build that already takes over an
# hour, for tests that exercise upstream's own logic rather than anything
# packaging can get wrong. The crates below are the self-contained ones: no
# network, no container, no terminal. The suite's genuinely environment-bound
# tests are #[ignore]d upstream anyway - a live API key for
# core/tests/suite/live_cli.rs, tmux for tui/tests/suite/resize_reflow.rs - and
# the landlock tests self-skip when the kernel lacks support.
# --release reuses the artifacts built in %%build instead of recompiling the
# whole dependency graph with the dev profile.
%cargo_test -- --release -p codex-protocol -p codex-apply-patch \
    -p codex-execpolicy -p codex-file-search -p codex-config

%files
%license LICENSE NOTICE
%doc README.md CHANGELOG.md docs/
%{_bindir}/codex
%{_libexecdir}/codex/

%files bash-completion
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/codex

%files fish-completion
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/codex.fish

%files zsh-completion
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_codex

%changelog
