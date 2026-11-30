#
# spec file for package islamic-library
#
# Copyright (c) 2026 SUSE LLC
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

%global appid io.github.ikhlasulov.IslamicLibrary
Name:           islamic-library
Version:        0.2.0
Release:        0
Summary:        Offline Quran, hadith collections and prayer lessons
License:        GPL-3.0-or-later AND CC0-1.0
URL:            https://github.com/ikhlasulov/islamic-library
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
BuildRequires:  appstream-glib
BuildRequires:  cargo
BuildRequires:  cmake >= 3.21
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  ninja
BuildRequires:  zstd
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Widgets) >= 6.5

%description
Islamic Library is a native Linux application for reading the Quran with
translations and tafsir, browsing nine hadith collections in Arabic and
Russian, and learning the prayer step by step, including wudu and prayer
positions. Everything is stored locally: no account, no telemetry and no
network connection are required. The data core is written in Rust and
exposed through a small C ABI to a Qt 6 Widgets frontend.

%prep
%autosetup -a1

%build
# Let rpmbuild extract the symbols instead of stripping them in the cargo profile
export CARGO_PROFILE_RELEASE_STRIP=none
%cmake_qt6 -S ui
%{qt6_build}

%install
%{qt6_install}
# CMake installs the Rust cdylib without the executable bit
chmod 0755 %{buildroot}%{_libdir}/libislamic_library_core.so

%check
export QT_QPA_PLATFORM=offscreen
cargo test --workspace --locked
%ctest
desktop-file-validate %{buildroot}%{_datadir}/applications/%{appid}.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/%{appid}.metainfo.xml

%files
%doc README.md README.ru.md
%license LICENSE
%{_bindir}/%{name}
%{_libdir}/libislamic_library_core.so
%{_datadir}/%{name}
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/*/apps/%{appid}.png
%{_datadir}/metainfo/%{appid}.metainfo.xml

%changelog
