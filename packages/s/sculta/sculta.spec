#
# spec file for package sculta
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


Name:           sculta
Version:        0.5.1
Release:        0
Summary:        Headless pure-Rust 3D modeling engine for AI agents
# Legal-Review-Notice: tag covers the whole linked set (the shipped binaries
# statically link their vendored Rust dependencies):
# - Derivation: cargo tree --offline -e normal over -p sculta-cli, -p sculta-mcp,
#   -p sculta-server: 14 linked of 17 vendored (jpeg-feature crates unbuilt).
# - MIT OR Apache-2.0 duals elected as both ids; zmij MIT-only; memchr carries
#   Unlicense too; Unicode-3.0 comes from unicode-ident.
# - No copyleft beyond upstream's own GPL-3.0-or-later; fastlibjpeg (MIT)
#   likewise only builds under the opt-in jpeg feature.
License:        GPL-3.0-or-later AND Apache-2.0 AND MIT AND Unlicense AND Unicode-3.0
URL:            https://github.com/wrong-nebula/sculta
Source0:        %{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
BuildRequires:  cargo
BuildRequires:  cargo-packaging
# upstream declares rust-version = "1.82" in the workspace manifest and cargo
# refuses to build below it
BuildRequires:  rust >= 1.82
ExclusiveArch:  %{rust_tier1_arches}

%description
Sculta is a headless pure-Rust 3D modeling engine for AI agents, an
independent alternative to headless Blender: B-rep modeling with a
command line interface and an MCP server. This package ships the sculta
command line tool, the sculta-mcp MCP server and the sculta-server HTTP
microservice.

%prep
%autosetup -a1 -p1

%build
%{cargo_build} -p sculta-cli -p sculta-mcp -p sculta-server

%install
install -D -m 0755 target/release/sculta %{buildroot}%{_bindir}/sculta
install -D -m 0755 target/release/sculta-mcp %{buildroot}%{_bindir}/sculta-mcp
install -D -m 0755 target/release/sculta-server %{buildroot}%{_bindir}/sculta-server

%check
# Tests run under upstream CI's optimized ci profile; the debug-profile
# timing limits flake on loaded workers.
export RUST_MIN_STACK=16777216
%{cargo_test} --profile ci

%files
%license LICENSE
%doc README.md
%{_bindir}/sculta
%{_bindir}/sculta-mcp
%{_bindir}/sculta-server

%changelog
