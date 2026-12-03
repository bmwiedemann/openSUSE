#
# spec file for package md4qt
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


# Uses ECMInstalledLibraryCheck
%define kf6_version 6.30
#
%define sover 5_5
#
Name:           md4qt
Version:        5.5.0
Release:        0
Summary:        C++ library for parsing Markdown
License:        MIT
URL:            https://invent.kde.org/libraries/md4qt
Source0:        https://download.kde.org/stable/md4qt/%{version}/md4qt-%{version}.tar.xz
Source1:        https://download.kde.org/stable/md4qt/%{version}/md4qt-%{version}.tar.xz.sig
# https://invent.kde.org/sysadmin/release-keyring/-/blob/master/keys/imironchik@key1.asc?ref_type=heads
Source2:        md4qt.keyring
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Test)

%description
md4qt is a C++ library for parsing Markdown.
md4qt supports CommonMark 0.31.2 Spec, and some GitHub extensions, such as
tables, footnotes, tasks lists, strikethroughs, LaTeX Maths injections, GitHub's auto-links.

%package -n libmd4qt%{sover}
Summary:        C++ library for parsing Markdown

%description -n libmd4qt%{sover}
md4qt is a C++ library for parsing Markdown.
md4qt supports CommonMark 0.31.2 Spec, and some GitHub extensions, such as
tables, footnotes, tasks lists, strikethroughs, LaTeX Maths injections, GitHub's auto-links.

%package devel
Summary:        Development files for md4qt
Requires:       libmd4qt%{sover} = %{version}

%description devel
md4qt is a C++ library for parsing Markdown.
md4qt supports CommonMark 0.31.2 Spec, and some GitHub extensions, such as
tables, footnotes, tasks lists, strikethroughs, LaTeX Maths injections, GitHub's auto-links.

%prep
%autosetup -p1

%build
%cmake_kf6 \
  -DBUILD_SHARED_LIBS:BOOL=TRUE

%kf6_build

%install
%kf6_install

%check
%ctest

%ldconfig_scriptlets -n libmd4qt%{sover}

%files -n libmd4qt%{sover}
%license LICENSES/*
%doc README.md
%{_kf6_libdir}/libmd4qt.so.*

%files devel
%{_includedir}/md4qt/
%{_kf6_libdir}/libmd4qt.so
%{_kf6_cmakedir}/md4qt/

%changelog

