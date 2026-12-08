#
# spec file for package cosmic-ext-tasks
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


%define         appid dev.edfloreshz.Tasks
Name:           cosmic-ext-tasks
Version:        0.3.1
Release:        0
Summary:        Task Management app for COSMIC DE
License:        GPL-3.0-only
URL:            https://github.com/cosmic-utils/tasks
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
# PATCH-FIX-UPSTREAM Fix wl-clipboard-rs compilation with Rust 1.83+ never-type fallback
Patch0:         cosmic-ext-tasks-wl-clipboard-rs-type-inference.patch
BuildRequires:  c++_compiler
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  git-core
BuildRequires:  hicolor-icon-theme
BuildRequires:  just
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.90
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(xkbcommon)

%description
%{summary}.

%prep
%autosetup -a1 -p1
new_hash=$(sha256sum vendor/wl-clipboard-rs-0.7.0/src/copy.rs | cut -d' ' -f1)
sed -i -e "s/\"5888747756b71bf48d6a2ce4ba1471bb1bcae00853457f9b9d20f1a362c6d207\"/\"$new_hash\"/" vendor/wl-clipboard-rs-0.7.0/.cargo-checksum.json

%build
just build-release

%install
just rootdir=%{buildroot} prefix=%{_prefix} install
%fdupes %{buildroot}

%check
%{cargo_test}

%files
%license LICENSE
%doc README.md
%{_bindir}/tasks
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/*/apps/%{appid}.svg
%{_datadir}/metainfo/%{appid}.metainfo.xml

%changelog
