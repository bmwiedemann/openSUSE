#
# spec file for package goose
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


%global goose_features aws-providers,otel,rustls-tls,system-keyring,disable-update
Name:           goose
Version:        1.64.0
Release:        0
Summary:        Extensible open source AI agent that automates engineering tasks
# Legal-Review-Notice: the tag below covers the whole linked set (the shipped
# binary statically links its vendored Rust dependencies), derived as:
# - "cargo tree --offline -p goose-cli -e normal --no-default-features
#   --features %%{goose_features}" over the vendored tree (1111 crates vendored).
# - Linked: 486 third-party crates plus the nine goose workspace crates (the
#   code-mode, local-inference and cuda branches are not built).
# - The cudaforge git dependency is unused (only the cuda branch needs it).
# - Elections: Apache-2.0 where offered else MIT; no other "OR" adds an id:
#   Unlicense/MIT x9 to MIT, adler2/ryu to Apache-2.0, LLVM-exception untaken.
# - LGPL-3.0-or-later from ansi_colours (via bat); MPL-2.0 from option-ext;
#   Unicode-3.0 from the ICU crates, unicode-ident and friends.
# - CDLA-Permissive-2.0 from webpki-roots; ISC from rustls-webpki, untrusted
#   and the aws-lc pair (ring is not linked).
# - BSD-3-Clause from ten: subtle, brotli, encoding_rs, matchit, the alloc pair,
#   the zstd trio and aws-lc-sys (brotli-decompressor elects MIT instead).
# - Zlib from foldhash and zlib-rs; MIT-0 from borrow-or-share; bzip2-1.0.6
#   from libbz2-rs-sys; MIT from the 106 MIT-only crates.
# Upstream removed Nostr session sharing in this release (the goose/nostr
# feature and session/nostr_share.rs are gone), so the bitcoin_hashes/secp256k1
# crates that carried the previous CC0-1.0 entry left the linked graph with it.
# - BSD-2-Clause: zstd-sys (BSD-3-Clause AND BSD-2-Clause) and the bundled
#   oniguruma (onig_sys declares only MIT; text in oniguruma/COPYING).
# - zerocopy names BSD-2-Clause only as an untaken choice branch.
# MPL-2.0 section 3.2 and the LGPL-3.0 source requirement
# are satisfied because the complete vendor-crates.tar.zst ships in the src.rpm;
# the two texts are additionally installed as %%license files.
# crates/goose-mcp include_str!()s six minified JavaScript/CSS
# libraries -- chart.js (MIT), d3 (ISC), d3-sankey
# (BSD-3-Clause), leaflet (BSD-2-Clause), leaflet.markercluster (MIT) and
# mermaid (MIT) -- into the binary, but goose-mcp is a default cargo feature
# and this spec builds with --no-default-features, so that crate is never
# compiled (no "Compiling goose-mcp" in the build log) and none of the six is
# linked into what we ship. Their texts, which upstream keeps in
# crates/goose-mcp/licenses/, still ship as %%license files; every identifier
# they carry is already held above by a Rust crate, so none of them supports an
# entry in the tag.
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND LGPL-3.0-or-later AND MIT AND MIT-0 AND MPL-2.0 AND Unicode-3.0 AND Zlib AND bzip2-1.0.6
URL:            https://github.com/aaif-goose/goose
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor-crates.tar.zst
# cargo_vendor runs with filter=true, so crates no Linux target uses are
# emptied at vendor time (the winapi-*/windows_* import libs and wit-bindgen's
# wasm-only objects are gone from the tarball). Two Windows-only object sets
# inside Linux-used crates are kept and declared below instead (43 files):
# aws-lc-sys builder/prebuilt-nasm
# (26 MSVC objects, used only by use_prebuilt_nasm(), which is
# windows-x86_64-only) and ring pregenerated *-nasm.o/*-win32n.o (17, used
# only when build.rs picks a use_nasm() target, i.e. Windows; Linux builds
# from the pregenerated C and elf-format sources). The remaining binaries
# are test fixtures under tests/ dirs, named below.
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/aws-lc-sys-*/builder/prebuilt-nasm/*.obj -- other-platform: Windows MSVC objects used only by use_prebuilt_nasm() on windows-x86_64 builds without nasm; Linux builds compile the C sources
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/ring-*/pregenerated/*.o -- other-platform: Windows COFF objects used only when build.rs picks a use_nasm() Windows target without nasm; Linux builds use the pregenerated C/elf sources
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/libloading-*/tests/*.dll -- test-data: fixtures loaded only by libloading's #![cfg(windows)] tests/windows.rs
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/async-compression-*/tests/artifacts/*.zst -- test-data: zstd decode-test corpus (lib.rs.zst needs its dictionary-rust file, long-window-size-lib.rs.zst needs a 2G window); both decode to the crate's own test lib.rs, never executed
# PATCH-FIX-OPENSUSE goose-system-libdbus.patch mpluskal@suse.com -- link the system libdbus instead of the copy bundled in libdbus-sys; not sent upstream because upstream needs the vendored build for its portable/musl binaries
Patch0:         goose-system-libdbus.patch
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  memory-constraints
BuildRequires:  pkgconfig
# upstream declares rust-version = "1.95.0" in the workspace manifest and cargo
# refuses to build below it
BuildRequires:  rust >= 1.95.0
# libdbus-sys (via keyring -> dbus-secret-service) probes for it; the floor is
# the one its build script passes to pkg-config
BuildRequires:  pkgconfig(dbus-1) >= 1.6
# Four C libraries are compiled into the binary from crate-bundled sources and
# cannot be unbundled without patching the feature selection upstream picked:
# sqlx requests libsqlite3-sys with "bundled", so SQLite is the cc-compiled
# amalgamation and NOT the system library; zstd-sys and onig_sys only use
# pkg-config behind a feature/env switch neither sqlx nor bat sets; aws-lc-sys
# (pulled in by rustls) has no system-library mode at all. Declare them so the
# bundled CVE surface is visible to the distribution.
Provides:       bundled(aws-lc) = 5.16.0
Provides:       bundled(libzstd) = 1.6.0
Provides:       bundled(oniguruma) = 6.9.10
Provides:       bundled(sqlite3) = 3.54.1
ExclusiveArch:  %{rust_tier1_arches}

%description
goose is an extensible open source AI agent that goes beyond code suggestions:
it installs, executes, edits and tests with any large language model, and
drives external tools over the Model Context Protocol.

This package ships the command line agent. The "code mode" and local inference
features are not enabled: both need a build-time download of a prebuilt V8 or
llama.cpp, which an offline distribution build cannot do. Telemetry reporting
is not compiled in either.

%package bash-completion
Summary:        Bash completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command line completion support for %{name}.

%package fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
Fish command line completion support for %{name}.

%package zsh-completion
Summary:        Zsh completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
Zsh command line completion support for %{name}.

%prep
%autosetup -p1 -a1
# upstream pins an exact toolchain here and the build would call out to rustup
rm -f rust-toolchain.toml
# hermit launchers that download cmake/node/rust on first use
rm -rf bin

%build
%limit_build -m 2000
# named bins rather than --bins: 1.48.0 added mcp_conformance_driver, a CI-only
# harness we neither ship nor want to compile
%cargo_build -- -p goose-cli --bin goose --bin generate_manpages --no-default-features --features %{goose_features}

%install
install -D -m 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}

# shell completions, straight from the clap definitions
install -d %{buildroot}%{_datadir}/bash-completion/completions \
           %{buildroot}%{_datadir}/fish/vendor_completions.d \
           %{buildroot}%{_datadir}/zsh/site-functions
%{buildroot}%{_bindir}/%{name} completion bash > %{buildroot}%{_datadir}/bash-completion/completions/%{name}
%{buildroot}%{_bindir}/%{name} completion fish > %{buildroot}%{_datadir}/fish/vendor_completions.d/%{name}.fish
%{buildroot}%{_bindir}/%{name} completion zsh  > %{buildroot}%{_datadir}/zsh/site-functions/_%{name}

# man pages: upstream ships a generator binary that walks the same clap tree
CARGO_MANIFEST_DIR=$PWD/crates/goose-cli target/release/generate_manpages
install -d %{buildroot}%{_mandir}/man1
install -m 0644 target/man/*.1 %{buildroot}%{_mandir}/man1/

# licences of the two copyleft crates linked into the binary
install -m 0644 vendor-crates/ansi_colours-*/LICENSE LICENSE.ansi_colours
install -m 0644 vendor-crates/option-ext-*/LICENSE.txt LICENSE.option-ext

# the bundled oniguruma holds the only BSD-2-Clause in the linked set; the
# onig_sys manifest declares only MIT, so nothing else ships the text
install -m 0644 vendor-crates/onig_sys-*/oniguruma/COPYING LICENSE.oniguruma

%fdupes -s %{buildroot}%{_prefix}

%check
# The workspace test suite is not run: goose-cli's scenario_tests drive live
# provider back ends (crates/goose-cli/src/scenario_tests/provider_configs.rs
# reads OPENAI_API_KEY, ANTHROPIC_API_KEY and friends and opens sockets to the
# vendors), so it neither builds a useful signal offline nor passes without
# credentials. Exercise the produced binary instead -- this already covers the
# clap tree, the config loader and the provider catalogue.
%{buildroot}%{_bindir}/%{name} --version
%{buildroot}%{_bindir}/%{name} info
# the self-updater is compiled out, so the subcommand must be gone
if %{buildroot}%{_bindir}/%{name} update --help >/dev/null 2>&1; then
    echo "ERROR: the update subcommand is still present" >&2
    exit 1
fi

%files
%license LICENSE LICENSE.ansi_colours LICENSE.oniguruma LICENSE.option-ext
%license crates/goose-mcp/licenses/*.license
%doc README.md CONTRIBUTING.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}*.1%{?ext_man}

%files bash-completion
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/%{name}

%files fish-completion
%dir %{_datadir}/fish
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/%{name}.fish

%files zsh-completion
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
%{_datadir}/zsh/site-functions/_%{name}

%changelog
