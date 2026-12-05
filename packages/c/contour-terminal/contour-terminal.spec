#
# spec file for package contour-terminal
#
# Copyright (c) 2024 SUSE LLC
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


Name:           contour-terminal
Version:        0.8.0.9335
Release:        0
Summary:        Modern C++ Terminal Emulator
License:        Apache-2.0
URL:            https://github.com/contour-terminal/contour
Source0:        https://github.com/contour-terminal/contour/archive/refs/tags/v%{version}.tar.gz
BuildRequires:  appstream-glib
BuildRequires:  ccache
BuildRequires:  cmake >= 3.25
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  cmake(Microsoft.GSL)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Gui)
BuildRequires:  cmake(Qt6GuiPrivate)
BuildRequires:  cmake(Qt6Multimedia)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Qml)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6QuickControls2)
BuildRequires:  cmake(Qt6ShaderTools)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(boxed-cpp) >= 1.4.3
BuildRequires:  cmake(libunicode) >= 0.9.4
BuildRequires:  cmake(reflection-cpp)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(libssh2)
BuildRequires:  pkgconfig(libsystemd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(tic)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(yaml-cpp)
Requires:       qt6-declarative-imports
Requires:       qt6-multimedia-imports
Requires:       qt6-qt5compat-imports
Recommends:     kf5-filesystem
Recommends:     kio
Recommends:     libsixel-utils
Conflicts:      QGnomePlatform-qt6
ExclusiveArch:  x86_64

%description
Contour is a modern and actually fast, modal, virtual terminal emulator,
for everyday use. It is aiming for power users with a modern feature mindset.

%prep
%autosetup -n contour-%{version}

%build
%cmake \
	-DCONTOUR_USE_CPM=OFF \
	-DCONTOUR_WITH_UTEMPTER=OFF \
	-DCONTOUR_TESTING=OFF \
	%{nil}
%cmake_build

%install
%cmake_install

rm %{buildroot}%{_datadir}/contour/{LICENSE.txt,README.md}
%fdupes %{buildroot}%{_prefix}/lib/systemd/user

%check
desktop-file-validate \
     %{buildroot}/%{_datadir}/applications/*.desktop
appstream-util validate-relax --nonet \
     %{buildroot}/%{_datadir}/metainfo/*.xml

%files
%license LICENSE.txt vendor/core-cpp/NOTICE
%doc README.md
%{_bindir}/contour
%{_datadir}/applications/*.desktop
%dir %{_datadir}/kio
%dir %{_datadir}/kio/servicemenus
%{_datadir}/kio/servicemenus/*.desktop
%dir %{_datadir}/contour
%dir %{_datadir}/contour/shell-integration
%{_datadir}/contour/shell-integration/shell-integration.bash
%{_datadir}/contour/shell-integration/shell-integration.fish
%{_datadir}/contour/shell-integration/shell-integration.pwsh
%{_datadir}/contour/shell-integration/shell-integration.tcsh
%{_datadir}/contour/shell-integration/shell-integration.zsh
%exclude %{_datadir}/terminfo/c/contour
%{_datadir}/icons/hicolor/*/apps/*.png
%{_datadir}/metainfo/org.contourterminal.Contour.metainfo.xml
%{_prefix}/lib/systemd/user/app-org.contourterminal.Contour@.service.d
%{_prefix}/lib/systemd/user/app-org.contourterminal.Contour-.scope.d
%{_prefix}/lib/systemd/user/app-gnome-org.contourterminal.Contour-.scope.d
%{_prefix}/lib/systemd/user/app-glib-org.contourterminal.Contour-.scope.d

%changelog
