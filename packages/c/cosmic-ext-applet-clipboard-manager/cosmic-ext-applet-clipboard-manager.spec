#
# spec file for package cosmic-ext-applet-clipboard-manager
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


%define         appname io.github.wiiznokes.cosmic-ext-applet-clipboard-manager
Name:           cosmic-ext-applet-clipboard-manager
Version:        0.1.0+git20241008.f349d15
Release:        0
Summary:        Clipboard manager for COSMIC
License:        GPL-3.0-only
URL:            https://github.com/wiiznokes/clipboard-manager
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
# PATCH-FIX-UPSTREAM Fix wl-clipboard-rs compilation with Rust 1.83+ never-type fallback
Patch0:         cosmic-ext-applet-clipboard-manager-wl-clipboard-rs-type-inference.patch
BuildRequires:  cargo-packaging
BuildRequires:  hicolor-icon-theme
BuildRequires:  just
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.80
BuildRequires:  update-desktop-files
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(xkbcommon)

%description
The goal is to make a simple yet fast clipboard history, with a focus on UX,
rapidity and security.

Currently support storing the history on disk, search, delete

%prep
%autosetup -a1 -p1
new_hash=$(sha256sum vendor/wl-clipboard-rs/src/copy.rs | cut -d' ' -f1)
sed -i -e "s/\"a45031f14a5e1ebef7f4c90fd6c6a4aab5b704700d6ce0840cce537acb399f4d\"/\"$new_hash\"/" vendor/wl-clipboard-rs/.cargo-checksum.json

%build
just build-release

%install
just rootdir=%{buildroot} prefix=%{_prefix} install
%suse_update_desktop_file %{appname}

%if 0%{?suse_version} >= 1600
mkdir -p %{buildroot}%{_distconfdir}/profile.d
mv %{buildroot}%{_sysconfdir}/profile.d/%{name}.sh \
   %{buildroot}%{_distconfdir}/profile.d/%{name}.sh
%endif

%check
%{cargo_test}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_datadir}/applications/%{appname}.desktop
%{_datadir}/icons/hicolor/scalable/apps/%{appname}-symbolic.svg

%if 0%{?suse_version} >= 1600
%{_distconfdir}/profile.d/%{name}.sh
%else
%{_sysconfdir}/profile.d/%{name}.sh
%endif

%changelog
