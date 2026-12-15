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
Version:        0.4.6
Release:        0
Summary:        Headless pure-Rust 3D modeling engine for AI agents
# Legal-Review-Notice: tag covers the whole linked set (the shipped binaries
# statically link their vendored Rust dependencies):
# - Derivation: cargo tree --offline -e normal over -p forma-cli, -p forma-mcp,
#   -p forma-server (14 third-party crates at Cargo.lock versions).
# - MIT OR Apache-2.0 duals elected as both ids; zmij MIT-only; memchr carries
#   Unlicense too; Unicode-3.0 comes from unicode-ident.
# - No copyleft beyond upstream's own GPL-3.0-or-later.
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
command line interface and an MCP server. This package ships the forma
command line tool, the forma-mcp MCP server and the forma-server HTTP
microservice (the binaries still carry the pre-rename forma names at
this version).

%prep
%autosetup -a1 -p1

%build
%{cargo_build} -p forma-cli -p forma-mcp -p forma-server

%install
install -D -m 0755 target/release/forma %{buildroot}%{_bindir}/forma
install -D -m 0755 target/release/forma-mcp %{buildroot}%{_bindir}/forma-mcp
install -D -m 0755 target/release/forma-server %{buildroot}%{_bindir}/forma-server

%check
%{cargo_test}

%files
%license LICENSE
%doc README.md
%{_bindir}/forma
%{_bindir}/forma-mcp
%{_bindir}/forma-server

%changelog
