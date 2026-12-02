#
# spec file for package bino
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


Name:           bino
Version:        2.8
Release:        0
Summary:        3D video player
# Legal-Review-Notice: src/log.*, src/screen.* and tinyobjloader are MIT;
# the AppStream metadata and CMake build file are FSFAP. The embedded
# fast_float 8.0.2 is used under its MIT grant.
License:        FSFAP AND GPL-3.0-or-later AND MIT
URL:            https://bino3d.org/
Source0:        https://bino3d.org/releases/%{name}-%{version}.tar.gz
Source1:        https://bino3d.org/releases/%{name}-%{version}.tar.gz.sig
Source2:        https://marlam.de/key.txt#/%{name}.keyring
# PATCH-FIX-OPENSUSE bino-gles-gl-constants.patch -- define desktop-GL enumerators missing from OpenGL ES headers to fix the aarch64 build
Patch0:         bino-gles-gl-constants.patch
BuildRequires:  appstream-glib
BuildRequires:  cmake >= 3.12
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  gpg2
BuildRequires:  hicolor-icon-theme
BuildRequires:  ninja
BuildRequires:  cmake(Qt6LinguistTools) >= 6.7.0
BuildRequires:  cmake(Qt6Multimedia) >= 6.7.0
BuildRequires:  cmake(Qt6OpenGLWidgets) >= 6.7.0
Provides:       bundled(fast_float) = 8.0.2
Provides:       bundled(tinyobjloader) = 2.0.0
# pandoc is not available on i586; upstream skips the manual/man page without it
%ifnarch i586
BuildRequires:  pandoc
%endif

%description
Bino is a video player with a focus on stereoscopic 3D and surround video.
It supports 3D images and videos in various formats, 180° and 360° surround
content, and multiple 3D display modes.

%prep
export GNUPGHOME="%{_builddir}/bino-gnupg"
mkdir -p -m 700 "$GNUPGHOME"
gpg --batch --import %{SOURCE2}
gpg --batch --verify %{SOURCE1} %{SOURCE0}
unset GNUPGHOME
%autosetup -p1

%build
%cmake_qt6 \
    -DCMAKE_DISABLE_FIND_PACKAGE_QVR:BOOL=ON
%{qt6_build}

%install
%{qt6_install}
%ifnarch i586
mkdir -p %{buildroot}%{_defaultdocdir}/%{name}
mv %{buildroot}%{_datadir}/doc/bino/bino-manual.* \
    %{buildroot}%{_defaultdocdir}/%{name}/
rmdir %{buildroot}%{_datadir}/doc/bino
%endif

%check
export QT_QPA_PLATFORM=offscreen
build/bino --version
desktop-file-validate %{buildroot}%{_datadir}/applications/org.bino3d.bino.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/org.bino3d.bino.metainfo.xml

%files
%license LICENSE.md
%doc NEWS.md README.md
%ifnarch i586
%doc %{_defaultdocdir}/%{name}/bino-manual.css
%doc %{_defaultdocdir}/%{name}/bino-manual.html
%endif
%{_bindir}/%{name}
%{_datadir}/applications/org.bino3d.bino.desktop
%{_datadir}/icons/hicolor/*/apps/org.bino3d.bino.*
%{_datadir}/metainfo/org.bino3d.bino.metainfo.xml
%ifnarch i586
%{_mandir}/man1/%{name}.1%{?ext_man}
%endif

%changelog
