#
# spec file for package arti
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Eyad Issa <eyadlorenzo@gmail.com>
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


%global git_hash 1feb307b60d84e6e87d5477728d2465b785e2f42

Name:           arti
Version:        2.9.0
Release:        0
Summary:        A WIP implementation of Tor, in Rust
License:        (Apache-2.0 OR MIT) AND LGPL-3.0-only
URL:            https://gitlab.torproject.org/tpo/core/arti
Source0:        https://gitlab.torproject.org/tpo/core/arti/-/archive/arti-v%{version}/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
Patch0:         arti-cargo-auditable-feature.patch
BuildRequires:  cargo-packaging
BuildRequires:  memory-constraints
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.92
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
ExclusiveArch:  %{rust_tier1_arches} riscv64

%description
Arti is a work in progress Rust-based implementation of the Tor
anonymity protocols, designed to be modular, reusable and easy to
audit.

Arti can act as a SOCKS proxy that uses the Tor network.

This package provides the `arti` binary.

%prep
%autosetup -p1 -a1 -n arti-arti-v%{version}-%{git_hash}

%build
%limit_build -m 8000
%{cargo_build} -p arti

%install
%{cargo_install -p crates/arti}

%check
# Test executables do not need audit metadata; cargo-auditable can
# misapply workspace feature names while compiling examples.
unset LIBSSH2_SYS_USE_PKG_CONFIG
%{__cargo} test %{__cargo_common_opts} %{__cargo_build_opts} --no-fail-fast

%files
%doc CHANGELOG.md README.md
%license LICENSE-APACHE LICENSE-MIT
%{_bindir}/%{name}

%changelog
