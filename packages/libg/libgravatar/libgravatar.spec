#
# spec file for package libgravatar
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


%define kf6_version 6.30.0
%define qt6_version 6.9.0
#
%define kpim6_version 6.9.0
%define kpim6_soversion 6_9
%define ktextaddons_version 2.2.0
#
%bcond_without released
Name:           libgravatar
Version:        26.12.0
Release:        0
Summary:        Library to download and display gravatars
License:        LGPL-2.1-or-later
URL:            https://www.kde.org
Source0:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz
%if %{with released}
Source1:        https://download.kde.org/stable/release-service/%{version}/src/%{name}-%{version}.tar.xz.sig
Source2:        applications.keyring
%endif
BuildRequires:  kf6-extra-cmake-modules >= %{kf6_version}
BuildRequires:  cmake(KF6Config) >= %{kf6_version}
BuildRequires:  cmake(KF6I18n) >= %{kf6_version}
BuildRequires:  cmake(KF6KIO) >= %{kf6_version}
BuildRequires:  cmake(KF6TextWidgets) >= %{kf6_version}
BuildRequires:  cmake(KF6WidgetsAddons) >= %{kf6_version}
BuildRequires:  cmake(KPim6PimCommon) >= %{kpim6_version}
BuildRequires:  cmake(Qt6Network) >= %{qt6_version}
BuildRequires:  cmake(Qt6Widgets) >= %{qt6_version}
Obsoletes:      libKPim6Gravatar6-lang <= %{version}

%description
This package contains the debug categories for the libgravatar library.

%package -n libKPim6Gravatar%{kpim6_soversion}
Summary:        Libgravatar library for KDE PIM applications
Requires:       libgravatar
Obsoletes:      libKF5Gravatar5 < %{version}
Obsoletes:      libKPim5Gravatar5 < %{version}

%description -n libKPim6Gravatar%{kpim6_soversion}
libgravatar adds support for downloading and displaying gravatars in
applications.

%package devel
Summary:        Development package for libgravatar
Requires:       libKPim6Gravatar%{kpim6_soversion} = %{version}

%description devel
The development package for the libgravatar library.

%lang_package

%prep
%autosetup -p1

%build
%cmake_kf6

%kf6_build

%install
%kf6_install

%find_lang %{name} --all-name

%ldconfig_scriptlets -n libKPim6Gravatar%{kpim6_soversion}

%files
%{_kf6_debugdir}/libgravatar.categories
%{_kf6_debugdir}/libgravatar.renamecategories

%files -n libKPim6Gravatar%{kpim6_soversion}
%license LICENSES/*
%{_libdir}/libKPim6Gravatar.so.*

%files devel
%{_includedir}/KPim6/Gravatar/
%{_kf6_cmakedir}/KPim6Gravatar/
%{_kf6_libdir}/libKPim6Gravatar.so

%files lang -f %{name}.lang

%changelog
