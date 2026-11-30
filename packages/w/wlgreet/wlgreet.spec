#
# spec file for package wlgreet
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


Name:           wlgreet
Version:        0.5.0
Release:        0
Summary:        Raw wayland greeter for greetd
License:        GPL-3.0-only
Group:          System/Management
URL:            https://git.sr.ht/~kennylevinsen/wlgreet
Source:         %{name}-%{version}.tar.gz
# PATCH-FIX-UPSTREAM wayland-client-0_29.patch mcepl@suse.com
# Make the package compatible with wayland-client 0.31 and
Patch0:         wayland-client-0_31.patch
# PATCH-FIX-UPSTREAM fix-crash.patch mcepl@suse.com
# fixes on the previous patch
Patch1:         fix-crash.patch
Source1:        vendor.tar.gz
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  libxkbcommon-devel
Recommends:     greetd

%description
Raw wayland greeter for greetd, to be run under sway or similar.
Note that cage is currently not supported due to it lacking wlr-layer-shell-unstable support.

%prep
%autosetup -p1 -a1

%build
%{cargo_build}

%install
%{cargo_install}

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}

%changelog
