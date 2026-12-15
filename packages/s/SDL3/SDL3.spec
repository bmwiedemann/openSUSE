#
# spec file for package SDL3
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


%define sle_version 0
# The installed tests need gnome-desktop-testing, which is shipped in
# Tumbleweed and Slowroll (suse_version 1699) but not in Leap 16.x.
%if 0%{?suse_version} >= 1699 && 0%{?debug_build} == 0 && 0%{?asan_build} == 0
%define with_tests 1
%else
%define with_tests 0
%endif

Name:           SDL3
%define lname   libSDL3-0
Version:        3.4.22
Release:        0
Summary:        Simple DirectMedia Layer Library
License:        Zlib
Group:          Development/Libraries/X11
URL:            https://libsdl.org/
#Git-Clone:     https://github.com/libsdl-org/SDL
Source:         https://github.com/libsdl-org/SDL/releases/download/release-%version/SDL3-%version.tar.gz
Source2:        https://github.com/libsdl-org/SDL/releases/download/release-%version/SDL3-%version.tar.gz.sig
Source3:        %name.keyring
Source4:        baselibs.conf
Source5:        SDL3-tests-run
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  libdecor-devel
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(alsa) >= 1.0.11
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(ibus-1.0)
BuildRequires:  pkgconfig(ice)
# KMS/DRM driver needs libdrm and libgbm
BuildRequires:  pkgconfig(gbm) >= 11.1.0
BuildRequires:  pkgconfig(libdrm) >= 2.4.82
BuildRequires:  pkgconfig(libpipewire-0.3) >= 0.3.20
BuildRequires:  pkgconfig(libpulse-simple) >= 0.9
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(samplerate)
BuildRequires:  pkgconfig(udev)
BuildRequires:  pkgconfig(wayland-client) >= 1.18
BuildRequires:  pkgconfig(wayland-cursor)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xext)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xinerama)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xrandr)
BuildRequires:  pkgconfig(xscrnsaver)
BuildRequires:  pkgconfig(xtst)
BuildRequires:  pkgconfig(xxf86vm)

%description
Simple DirectMedia Layer (SDL) is a cross-platform library for
multi-media software, such as games and emulators. It provides a
generic API for access to audio, keyboard, mouse, and display
framebuffer.

%package -n %lname
Summary:        Simple DirectMedia Layer Library
Group:          System/Libraries

%description -n %lname
Simple DirectMedia Layer (SDL) is a cross-platform library for
multi-media software, such as games and emulators. It provides a
generic API for access to audio, keyboard, mouse, and display
framebuffer.

SDL uses dlopen, so if you experience problems under X11, check
again that libXrandr2 and libXi6 are in fact installed.

%package devel
Summary:        SDL3 Library Developer Files
Group:          Development/Libraries/X11
Requires:       %lname = %version-%release
Requires:       pkgconfig(gl)
Requires:       pkgconfig(glesv1_cm)
Requires:       pkgconfig(glesv2)
Requires:       pkgconfig(glu)
# You should not add pkgconfig(x11) to sdl-devel; as far as SDL is concerned, it is optional.
# (Think outputting to Wayland, KMSDRM, or null.)
# https://github.com/libsdl-org/sdl2-compat/issues/405

%description devel
This package contains files needed for development with the SDL
library.

%package devel-doc
Summary:        Manual pages for the SDL3 API
Group:          Documentation/Man
BuildArch:      noarch

%description devel-doc
This package contains manual pages (in troff format) for the
SDL3 C API.

%package tests
Summary:        Upstream testsuite for SDL3
License:        CC-BY-4.0 AND Zlib AND OFL-1.1 AND LicenseRef-SUSE-Public-Domain
Requires:       %lname = %version-%release
Requires:       gnome-desktop-testing

%description tests
This package contains the upstream SDL3 test programs and the
installed-tests metadata. Run them against the installed library with:

	%_libexecdir/SDL3-tests/run

%prep
%autosetup -p1

%build
%global _lto_cflags %_lto_cflags -ffat-lto-objects
# SDL_*_SHARED=false -> link to libs rather than dlopen.
%cmake \
%ifarch %ix86
	-DSDL_MMX:BOOL=OFF -DSDL_SSE:BOOL=OFF -DSDL_SSE2:BOOL=OFF \
%endif
	-DSDL_SSE3:BOOL=OFF -DSDL_3DNOW:BOOL=OFF \
	-DSDL_ALSA_SHARED:BOOL=OFF -DSDL_LIBSAMPLERATE_SHARED:BOOL=OFF \
	-DSDL_PIPEWIRE_SHARED:BOOL=OFF -DSDL_PULSEAUDIO_SHARED:BOOL=OFF \
	-DSDL_X11_SHARED:BOOL=OFF -DSDL_WAYLAND_SHARED:BOOL=OFF \
	-DSDL_KMSDRM_SHARED:BOOL=OFF \
	-DSDL_STATIC:BOOL=OFF -DSDL_STATIC_PIC:BOOL=ON -DSDL_RPATH:BOOL=OFF \
%if %with_tests
	-DSDL_TEST_LIBRARY:BOOL=ON -DSDL_TESTS:BOOL=ON \
	-DSDL_INSTALL_TESTS:BOOL=ON -DCMAKE_SKIP_BUILD_RPATH:BOOL=ON \
%else
	-DSDL_TEST_LIBRARY:BOOL=OFF \
%endif
	-DSDL_INSTALL_DOCS:BOOL=ON

%cmake_build

%install
%cmake_install
rm -Rf "%buildroot/%_datadir/licenses" # we use %%license

%if %with_tests
# The test helper library, headers and CMake target are build time only.
rm -f "%buildroot/%_libdir/libSDL3_test.a"
rm -f "%buildroot/%_libdir/cmake/SDL3/"SDL3test*.cmake
rm -f "%buildroot/%_includedir/SDL3/"SDL_test*.h
install -Dpm0755 "%SOURCE5" "%buildroot/%_libexecdir/SDL3-tests/run"
# Ship the attribution texts of the test code and data. test/LICENSE.txt
# would collide with the top-level LICENSE.txt in the license directory,
# so give it a distinct name.
install -Dpm0644 test/COPYING "%buildroot/%_licensedir/SDL3-tests/COPYING"
install -Dpm0644 test/LICENSE.txt "%buildroot/%_licensedir/SDL3-tests/LICENSE-test.txt"
install -Dpm0644 test/unifont-15.1.05-license.txt \
	"%buildroot/%_licensedir/SDL3-tests/unifont-15.1.05-license.txt"
# Ship the test binaries stripped, as build time debug data is not used.
find "%buildroot/%_libexecdir/installed-tests/SDL3" -type f -perm -u+x \
	-exec strip --strip-unneeded {} +
%endif

%ldconfig_scriptlets -n %lname

%files -n %lname
%license LICENSE.txt
%_libdir/libSDL3.so.0*

%files devel
%_libdir/libSDL3.so
%_includedir/SDL3/
%_libdir/pkgconfig/sdl3.pc
%_libdir/cmake/SDL3/

%files devel-doc
%_mandir/man3/*.3*

%if %with_tests
%files tests
%license LICENSE.txt
%license %_licensedir/SDL3-tests/COPYING
%license %_licensedir/SDL3-tests/LICENSE-test.txt
%license %_licensedir/SDL3-tests/unifont-15.1.05-license.txt
%dir %_libexecdir/SDL3-tests
%_libexecdir/SDL3-tests/run
%dir %_libexecdir/installed-tests
%dir %_libexecdir/installed-tests/SDL3
%_libexecdir/installed-tests/SDL3/*
%dir %_datadir/installed-tests
%dir %_datadir/installed-tests/SDL3
%_datadir/installed-tests/SDL3/*.test
%endif

%changelog
