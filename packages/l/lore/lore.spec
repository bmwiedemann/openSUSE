#
# spec file for package lore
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


%define __rustflags --cfg tokio_unstable --cfg uuid_unstable
# The cargo build macro's RUSTFLAGS replace config-file rustflags, so the
# --cfg flags upstream's config sets ride along in __rustflags instead.
# [patch.crates-io] pins quinn-proto and glob-match to vendor/ in the source tree.
Name:           lore
Version:        0.16.0
Release:        0
Summary:        Next-generation version control system for code and large binary assets
# Legal-Review-Notice: MIT upstream plus one MPL-2.0 vendored crate
# - MIT (LICENSE); cargo tree -p lore-client -p lore-server: 284 linked of 469
# - MPL-2.0-only option-ext 0.2.0 via directories/dirs-sys through lore-base
# - MPL-2.0 s3.2 satisfied: complete vendor-crates.tar.zst ships in the src.rpm
License:        MIT AND MPL-2.0
URL:            https://github.com/EpicGames/lore
# Source-Binary-Exception: lore-0.16.0.tar.gz:lore-0.16.0/lore-revision/native/swfs/win64/* -- other-platform: prebuilt SWFS static library, linked only for target_os windows (lore-revision/build.rs); the Linux build links nothing from this directory
Source0:        https://github.com/EpicGames/lore/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/ring-*/pregenerated/* -- other-platform: Windows COFF objects the Linux build does not use; it assembles the .S sources
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/winapi-*-gnu-*/lib/* -- other-platform: MinGW import libraries for GNU Windows targets
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/windows_*/lib/* -- other-platform: Windows import libraries for MSVC and gnullvm targets
# Source-Binary-Exception: vendor-crates.tar.zst:vendor-crates/wit-bindgen-*/src/rt/* -- other-platform: wasm relocatable objects, only linked for wasm targets
Source1:        vendor-crates.tar.zst
# the completion subpackages install into these shells' directories,
# which must be owned by an installed package at build time
BuildRequires:  bash-completion
# edition 2024 (workspace Cargo.toml) needs rust 1.85+; lockfile v4
BuildRequires:  cargo >= 1.85
BuildRequires:  cargo-packaging
BuildRequires:  fish
# ring, lz4-sys, zstd-sys and rpmalloc compile bundled C from the vendored sources
BuildRequires:  gcc
# limit_build caps cargo's job count by available memory (aarch64 OOM)
BuildRequires:  memory-constraints
BuildRequires:  zsh
ExclusiveArch:  %{rust_tier1_arches}

%description
Lore is an open source version control system designed for unprecedented
scalability of both data and teams. It is optimized for projects that
combine code with large binary assets, including games and entertainment,
and caters for the needs of developers and artists alike.

Lore is pre-1.0 and under active development. Interfaces, on-disk formats,
and APIs may change between releases.

This package ships the `lore` command-line client. The revision server
`loreserver` is in the lore-server subpackage.

%package server
Summary:        Lore revision control server
Requires:       %{name} = %{version}

%description server
The Lore revision control server: stores revisions, serves clients over QUIC,
and runs the lock, replication and notification services. The server starts
with sensible compiled-in defaults; point it at a config directory with
`--config` (or LORE_CONFIG_PATH) to override them.

%package -n %{name}-bash-completion
Summary:        Bash Completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description -n %{name}-bash-completion
Bash command line completion support for %{name}.

%package -n %{name}-fish-completion
Summary:        Fish Completion for %{name}
Requires:       %{name} = %{version}
Requires:       fish
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description -n %{name}-fish-completion
Fish command line completion support for %{name}.

%package -n %{name}-zsh-completion
Summary:        Zsh Completion for %{name}
Requires:       %{name} = %{version}
Requires:       zsh
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description -n %{name}-zsh-completion
Zsh command line completion support for %{name}.

%prep
%autosetup -p 1 -a 1

%build
# One lore-revision rustc peaks past 5 GB RSS: cap cargo's job count by the
# worker's available memory so parallel heavy crates do not OOM it.
%limit_build -m 2000
%{cargo_build} -p lore-client --bin lore
%{cargo_build} -p lore-server --bin loreserver

%install
install -D -m 0755 %{_builddir}/%{name}-%{version}/target/release/lore %{buildroot}%{_bindir}/lore
install -D -m 0755 %{_builddir}/%{name}-%{version}/target/release/loreserver %{buildroot}%{_bindir}/loreserver

# create the bash completion file
mkdir -p %{buildroot}%{_datarootdir}/bash-completion/completions/
%{buildroot}%{_bindir}/lore completions bash > %{buildroot}%{_datarootdir}/bash-completion/completions/lore

# create the fish completion file
mkdir -p %{buildroot}%{_datarootdir}/fish/vendor_completions.d/
%{buildroot}%{_bindir}/lore completions fish > %{buildroot}%{_datarootdir}/fish/vendor_completions.d/lore.fish

# create the zsh completion file
mkdir -p %{buildroot}%{_datarootdir}/zsh/site-functions/
%{buildroot}%{_bindir}/lore completions zsh > %{buildroot}%{_datarootdir}/zsh/site-functions/_lore

%check
# lore-integration-tests and lore-chaos-client need compose.yaml services and
# network; run the unit suites that work offline (same selection as Alpine).
%{cargo_test} -p lore -p lore-client

%files
%doc README.md
%license LICENSE
%{_bindir}/lore

%files server
%{_bindir}/loreserver

%files -n %{name}-bash-completion
%{_datarootdir}/bash-completion/completions/lore

%files -n %{name}-fish-completion
%{_datarootdir}/fish/vendor_completions.d/lore.fish

%files -n %{name}-zsh-completion
%{_datarootdir}/zsh/site-functions/_lore

%changelog
