#
# spec file for package fcitx5-m17n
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


Name:           fcitx5-m17n
Version:        5.1.9
Release:        0
Summary:        M17n input method engine for Fcitx5
License:        LGPL-2.1-or-later
URL:            https://github.com/fcitx/fcitx5-m17n
Source:         https://download.fcitx-im.org/fcitx5/%{name}/%{name}-%{version}.tar.zst
BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  pkgconfig
BuildRequires:  zstd
BuildRequires:  pkgconfig(Fcitx5Config)
BuildRequires:  pkgconfig(Fcitx5Core) >= 5.1.13
BuildRequires:  pkgconfig(Fcitx5Module)
BuildRequires:  pkgconfig(Fcitx5Utils)
BuildRequires:  pkgconfig(m17n-db)
BuildRequires:  pkgconfig(m17n-gui) >= 1.6.3
Requires:       fcitx5
# m17n-db is a data package, not a library: keep the package-name Requires
Requires:       m17n-db
Provides:       fcitx-m17n = %{version}
Obsoletes:      fcitx-m17n <= 0.2.4
%if 0%{?suse_version} >= 1550
%if 0%{?suse_version} < 1699
BuildRequires:  gcc15-c++
%else
BuildRequires:  gcc-c++
%endif
%else
BuildRequires:  gcc13-c++
%endif
%if 0%{?suse_version} <= 1520
BuildRequires:  pkgconfig(appstream-glib)
%endif

%description
M17n input method engine for Fcitx5.

%prep
%setup -q

%build
%if 0%{?suse_version} < 1550
export CC=%{_bindir}/gcc-13
export CXX=%{_bindir}/g++-13
%endif
%if 0%{?suse_version} >= 1600 && 0%{?suse_version} < 1699
export CC=%{_bindir}/gcc-15
export CXX=%{_bindir}/g++-15
%endif
%cmake
%make_build

%install
%cmake_install
%find_lang %{name}

%files -f %{name}.lang
%license LICENSES
%doc README.md
%{_fcitx5_libdir}/libm17n.so
%{_fcitx5_addondir}/m17n.conf
%{_fcitx5_datadir}/m17n
%{_datadir}/metainfo/org.fcitx.Fcitx5.Addon.M17N.metainfo.xml

%changelog
