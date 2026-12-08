#
# spec file for package glitchtip-cli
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


# Unreleased commit after 1.0.0: it fixes "login --url" not saving the URL,
# which made later commands send the token to the sentry.io default
%global commit d3f990db41d8d05c9450855dad2715ec77ecdd97
Name:           glitchtip-cli
Version:        1.0.1~git20260604.d3f990d
Release:        0
Summary:        Command-line client for GlitchTip
# glitchtip-cli is MIT; the rest comes from the crates of Cargo.lock, taking
# MIT or Apache-2.0 where a crate offers a choice
License:        MIT AND Apache-2.0 AND BSD-3-Clause AND CDLA-Permissive-2.0 AND ISC AND MPL-2.0 AND Unicode-3.0 AND Zlib
URL:            https://gitlab.com/glitchtip/glitchtip-cli
Source0:        https://gitlab.com/glitchtip/glitchtip-cli/-/archive/%{commit}/glitchtip-cli-%{commit}.tar.gz
# Crates of Cargo.lock, made by the cargo_vendor service
Source1:        vendor.tar.zst
BuildRequires:  cargo
BuildRequires:  cargo-packaging
# The release commands run git (propose-version, set-commits --auto)
Recommends:     git-core
ExclusiveArch:  %{rust_tier1_arches}
# SECTION test requirements
BuildRequires:  git-core
# /SECTION

%description
glitchtip-cli is the command-line client of GlitchTip, an open source
error tracking platform compatible with the Sentry SDKs. It manages
releases and deploys, sends test events and envelopes, and lists
organizations, projects, issues and events of a GlitchTip server.

%prep
%autosetup -p1 -n glitchtip-cli-%{commit} -a1

%build
%{cargo_build}

%install
install -D -m 0755 target/release/glitchtip-cli %{buildroot}%{_bindir}/glitchtip-cli

%check
%{cargo_test}

%files
%doc README.md
%license LICENSE
%{_bindir}/glitchtip-cli

%changelog
