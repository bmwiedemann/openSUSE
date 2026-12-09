#
# spec file for package SDL2
#
# Copyright (c) 2025 SUSE LLC and contributors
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


Name:           SDL2
Version:        2.32.10
Release:        0
Summary:        Simple DirectMedia Layer Library
License:        Zlib
Group:          Development/Libraries/X11
URL:            https://libsdl.org/
#Git-Clone:     https://github.com/libsdl-org/SDL
Source:         https://libsdl.org/release/%name-%version.tar.gz
Source2:        https://libsdl.org/release/%name-%version.tar.gz.sig
Source3:        %name.keyring
Source4:        SDL2-tests-run
Patch1:         sdl2-symvers.patch
Patch2:         alsa-sig.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  libdecor-devel
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(alsa) >= 1.0.11
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glesv1_cm)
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
BuildRequires:  pkgconfig(xxf86vm)
%define __global_provides_exclude_from %_libdir/SDL2

# The test programs link libSDL2 by soname, but SDL2 deliberately installs
# the library outside the loader path and excludes its provides so it can
# coexist with sdl2_compat. The runner sets LD_LIBRARY_PATH; drop the
# unsatisfiable soname dependency and require the package explicitly.
%global __requires_exclude ^libSDL2-2\\.0\\.so\\.0

# The non-interactive tests that upstream's test/check runs with the dummy
# drivers.
%global sdltests testatomic testaudioinfo testautomation testbounds testdisplayinfo testerror testevdev testfilesystem testkeys testlocale testplatform testpower testqsort testsurround testthread testtimer testver

%description
This is the "Simple DirectMedia Layer" library. It provides a generic
API for access to audio, keyboard, mouse, and display framebuffer
across multiple platforms.

This package is provided for corner cases when sdl2_compat is
insufficient. To use original SDL2, exercise with the
LD_LIBRARY_PATH="%_libdir/SDL2" mechanism.

SDL2 uses dlopen, so if you experience problems under X11, check
again that libXrandr2 and libXi6 are in fact installed.

%package tests
Summary:        Upstream testsuite for SDL2
Requires:       SDL2 = %{version}-%{release}
Requires:       coreutils
%if 0%{?__isa_bits} == 32
Requires:       libudev.so.1
%else
Requires:       libudev.so.1()(64bit)
%endif
Requires:       sed

%description tests
Upstream functional tests for SDL2. Install the SDL2 and SDL2-tests
packages and run /usr/libexec/SDL2-tests/run to validate the installed
library.

%prep
%autosetup -p1
perl -i -pe 's{\r\n}{\n}g' *.txt README.md

%build
%global _lto_cflags %_lto_cflags -ffat-lto-objects
# In this instance, we do want --with-pic because of libSDL2main.a.
%configure --with-pic --disable-alsa-shared --disable-video-directfb \
	--enable-video-kmsdrm --enable-video-wayland \
	--disable-fcitx \
%ifarch ix86
	--enable-sse2=no \
%endif
	--enable-sse3=no --disable-rpath --disable-3dnow
%make_build

# Build the upstream test programs against the just-built library. They
# are separate from the main build and link libSDL2 by soname, so at run
# time they use the installed library from the private SDL2 directory.
srcroot=$PWD
cd test
export LIBS="-L$srcroot/build/.libs"
export CFLAGS="%{optflags} -I$srcroot/include"
export PATH="$srcroot:$PATH"
%configure
# The shipped list is the upstream TESTS list. Fail loudly when upstream
# adds, removes or renames a test so coverage does not silently drift.
upstream_tests=$(make -s -f Makefile -pRrq : 2>/dev/null | sed -n 's/^TESTS = //p' | sed -e 's/\$(EXE)//g' -e 's/\$(NULL)//g')
[ -n "$upstream_tests" ] || { echo "cannot read TESTS from test/Makefile" >&2; exit 1; }
if [ "$(printf '%s\n' $upstream_tests | sort)" != "$(printf '%s\n' %{sdltests} | sort)" ]; then
	echo "shipped test list differs from upstream TESTS" >&2
	echo "upstream: $upstream_tests" >&2
	echo "shipped:  %{sdltests}" >&2
	exit 1
fi
%make_build %{sdltests}
cd "$srcroot"

%install
%make_install
b="%buildroot"
mkdir -pv "$b/%_libdir/SDL2"
mv -v "$b/%_libdir"/libSDL2-2.0.so.* "$b/%_libdir/SDL2/"
rm -Rf "$b/%_bindir" "$b/%_datadir" "$b/%_includedir" "$b/%_libdir/pkgconfig" \
	"$b/%_libdir"/lib* "$b/%_libdir/cmake"

# Install the upstream test suite for SDL2-tests. The source tree stays
# untouched so a later build-time check is not affected.
install -d "$b/%_libexecdir/SDL2-tests/bin"
for t in %{sdltests}; do
	[ -x "test/$t" ] || { echo "test binary $t not built" >&2; exit 1; }
	install -m 755 "test/$t" "$b/%_libexecdir/SDL2-tests/bin/"
done
install -m 755 %{SOURCE4} "$b/%_libexecdir/SDL2-tests/run"
grep -q '@LIBDIR@' "$b/%_libexecdir/SDL2-tests/run" || { echo 'LIBDIR placeholder not in runner' >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|g' "$b/%_libexecdir/SDL2-tests/run"

%files
%license LICENSE.txt
%_libdir/SDL2/

%files tests
%{_libexecdir}/SDL2-tests

%changelog
