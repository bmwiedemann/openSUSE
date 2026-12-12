#
# spec file for package qtspell-qt6
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a license
# that conforms to the Open Source Definition (Version 1.9) published by the
# Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

Name:           qtspell-qt6
Version:        1.0.2
Release:        0
Summary:        Spell checking for Qt6 text widgets
License:        GPL-3.0-or-later
URL:            https://github.com/manisandro/qtspell
Source0:        https://codeload.github.com/manisandro/qtspell/tar.gz/refs/tags/%{version}#/qtspell-%{version}.tar.gz
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(Qt6Linguist)
BuildRequires:  pkgconfig(Qt6Widgets)
BuildRequires:  pkgconfig(enchant-2)

%description
QtSpell adds spell-checking functionality to Qt's text widgets, using the
enchant spell-checking library.

%package -n libqtspell-qt6-1
Summary:        Spell checking for Qt6 text widgets
Requires:       iso-codes

%description -n libqtspell-qt6-1
QtSpell adds spell-checking functionality to Qt's text widgets, using the
enchant spell-checking library.

This package contains the shared library.

%package devel
Summary:        Development files for qtspell-qt6
Requires:       libqtspell-qt6-1 = %{version}-%{release}
Requires:       pkgconfig(Qt6Widgets)

%description devel
QtSpell adds spell-checking functionality to Qt's text widgets, using the
enchant spell-checking library.

This package contains the development headers and pkg-config file.

%post -n libqtspell-qt6-1 -p /sbin/ldconfig
%postun -n libqtspell-qt6-1 -p /sbin/ldconfig

%prep
%autosetup -n qtspell-%{version}

%build
%cmake -DQT_VER=6
%cmake_build

%install
%cmake_install

%files -n libqtspell-qt6-1
%license COPYING
%dir %{_datadir}/qt6/translations
%{_datadir}/qt6/translations/QtSpell_*.qm
%{_libdir}/libqtspell-qt6.so.1
%{_libdir}/libqtspell-qt6.so.1.0.0

%files devel
%{_includedir}/QtSpell-qt6/
%{_libdir}/libqtspell-qt6.so
%{_libdir}/pkgconfig/QtSpell-qt6.pc

%changelog
