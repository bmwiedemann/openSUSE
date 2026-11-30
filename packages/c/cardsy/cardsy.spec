#
# spec file for package cardsy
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


%define src_version 1.0.0-dev
%define app_id io.github.gnujason.cardsy

Name:           cardsy
Version:        1.0.0~dev
Release:        0
Summary:        Native Klondike solitaire game
License:        CC0-1.0 AND GPL-3.0-or-later
Group:          Amusements/Games/Cards
URL:            https://github.com/GnuJason/Cardsy
Source0:        Cardsy-%{src_version}.tar.gz
Patch0:         cardsy-install-layout-debug-info.patch
Patch1:         cardsy-increase-individual-card-backs-timeout.patch
BuildRequires:  AppStream
BuildRequires:  binutils
BuildRequires:  cmake >= 3.21
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  make
BuildRequires:  cmake(Qt6Test) >= 6.2
BuildRequires:  cmake(Qt6Widgets) >= 6.2

%description
Cardsy is a native Qt 6 Widgets Klondike solitaire game with mouse and
keyboard controls, undo, and optional local personal-photo card backs.
This package contains a development version toward Cardsy 1.0.0.

%prep
%autosetup -p1 -n Cardsy-%{src_version}

%build
%cmake -DBUILD_TESTING:BOOL=ON
%cmake_build

%install
%cmake_install

%check
%ctest

%files
%license LICENSING.md
%doc README.md docs
%{_bindir}/cardsy
%{_datadir}/applications/%{app_id}.desktop
%{_datadir}/metainfo/%{app_id}.metainfo.xml
%{_datadir}/icons/hicolor/16x16/apps/%{app_id}.png
%{_datadir}/icons/hicolor/48x48/apps/%{app_id}.png
%{_datadir}/icons/hicolor/256x256/apps/%{app_id}.png
%{_datadir}/icons/hicolor/scalable/apps/%{app_id}.svg
%dir %{_datadir}/licenses/%{app_id}
%license %{_datadir}/licenses/%{app_id}/COPYING
%license %{_datadir}/licenses/%{app_id}/ASSET-LICENSE

%changelog
