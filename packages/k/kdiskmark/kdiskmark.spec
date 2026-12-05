#
# spec file for package kdiskmark
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2020, Dmitry Sidorov <jonmagon@gmail.com>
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


%define _singleapplication_version 3.3.4
Name:           kdiskmark
Version:        3.3.0
Release:        0
Summary:        A simple open-source disk benchmark tool for Linux distros
License:        GPL-3.0-only
URL:            https://github.com/JonMagon/KDiskMark
Source0:        %{url}/releases/download/%{version}/kdiskmark-%{version}-source.tar.gz
# PATCH-FIX-UPSTREAM kdiskmark-fix-32bit-statfs.patch gh#JonMagon/KDiskMark#185 -- Fix narrowing conversion on 32-bit architectures
Patch0:         kdiskmark-fix-32bit-statfs.patch
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  update-desktop-files
BuildRequires:  cmake(PolkitQt6-1)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6LinguistTools)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Widgets)
Requires:       fio
Provides:       bundled(singleapplication) = %{_singleapplication_version}

%description
KDiskMark is an HDD and SSD benchmark tool with a very friendly graphical user interface.

%prep
%autosetup -p1

%build
%cmake
%cmake_build

%install
%cmake_install

%suse_update_desktop_file -i %{name} System Filesystem
%find_lang %{name} --with-qt

%files
%license LICENSE
%doc README.md
%{_kf6_applicationsdir}/%{name}.desktop
%{_kf6_bindir}/%{name}
%{_kf6_iconsdir}/hicolor
%{_kf6_iconsdir}/hicolor/*/*/*
%dir %{_kf6_sharedir}/%{name}
%dir %{_kf6_sharedir}/%{name}/%{name}
%{_kf6_sharedir}/%{name}/%{name}/translations
# Helper files
%{_libexecdir}/kdiskmark_helper
%{_kf6_dbuspolicydir}/dev.jonmagon.kdiskmark.helperinterface.conf
%{_kf6_sharedir}/dbus-1/system-services/dev.jonmagon.kdiskmark.helperinterface.service
%{_kf6_sharedir}/polkit-1/actions/dev.jonmagon.kdiskmark.helper.policy

%changelog
