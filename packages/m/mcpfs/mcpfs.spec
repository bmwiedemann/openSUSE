#
# spec file for package mcpfs
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless
# the license for the pristine package is not an Open Source License, in
# which case the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 2.0)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


Name:           mcpfs
Version:        0.1.0
Release:        0
Summary:        Expose MCP servers as a read-only filesystem
# Legal-Review-Notice: the tag below covers the whole linked set (all three
# shipped binaries statically link their vendored Rust dependencies):
# - Derived from "cargo tree --offline -p <each shipped binary> -e normal"
#   over the vendored tree (194 crates; Apache-2.0 where offered else MIT).
# - BSD-3-Clause from vmm-sys-util and the fuse-backend-rs/virtio-queue pair;
#   Unicode-3.0 from the ICU stack and unicode-ident.
License:        Apache-2.0 AND BSD-3-Clause AND MIT AND Unicode-3.0
URL:            https://github.com/openai/mcpfs
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
# vcpkg's Windows-only install fixtures, read only by its own test suite
# Source-Binary-Exception: vendor.tar.zst:vendor/vcpkg-*/test-data/** -- test-data: Windows install fixtures read only by vcpkg's own test suite, never executed by the Linux build
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  memory-constraints
BuildRequires:  pkgconfig
# the virtiofs integration test drives the python fixture over stdio
BuildRequires:  python3-base
BuildRequires:  pkgconfig(openssl)
ExclusiveArch:  %{rust_tier1_arches}

%description
mcpfs exposes one or more MCP servers as a read-only filesystem: open
resources and skill files with normal Unix tools, and run each mounted tool
as a shell command. It mounts locally with Linux FUSE, or serves the share
to a Linux guest over vhost-user virtio-fs with a small guest helper.

This package ships all three upstream binaries: the FUSE mount tool
(mcpfs-fusefs), the virtio-fs backend (mcpfs-virtiofs) and the guest helper
(mcpfs). Upstream marks it a developer demo, not production ready.

%prep
%autosetup -p1 -a1

%build
%limit_build -m 2000
# --workspace: the root package has members, so a bare build only makes the
# guest helper; upstream's own build line uses --workspace for all three bins
%cargo_build -- --workspace

%install
install -D -m 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -D -m 0755 target/release/%{name}-fusefs %{buildroot}%{_bindir}/%{name}-fusefs
install -D -m 0755 target/release/%{name}-virtiofs %{buildroot}%{_bindir}/%{name}-virtiofs
%fdupes -s %{buildroot}%{_prefix}

%check
# --workspace for the same reason: the fusefs, vfs and virtiofs suites live
# in the member crates, and the mount test is #[ignore]d upstream anyway
%cargo_test -- --workspace

%files
%license LICENSE NOTICE
%doc README.md
%{_bindir}/%{name}
%{_bindir}/%{name}-fusefs
%{_bindir}/%{name}-virtiofs

%changelog
