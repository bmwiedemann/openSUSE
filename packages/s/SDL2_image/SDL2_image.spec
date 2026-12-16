#
# spec file for package SDL2_image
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


Name:           SDL2_image
%define lname	libSDL2_image-2_0-0
Version:        2.8.12
Release:        0
Summary:        Simple DirectMedia Layer 2 image loading library
License:        Zlib
Group:          Development/Libraries/X11
URL:            https://libsdl.org/projects/SDL_image/
Source:         https://github.com/libsdl-org/SDL_image/releases/download/release-%version/SDL2_image-%version.tar.gz
Source2:        https://github.com/libsdl-org/SDL_image/releases/download/release-%version/SDL2_image-%version.tar.gz.sig
Source3:        SDL2_image-tests-run
Source8:        baselibs.conf
Source9:        %name.keyring
BuildRequires:  automake
BuildRequires:  dos2unix
BuildRequires:  libjpeg-devel
BuildRequires:  libtiff-devel
BuildRequires:  libtool
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(libavif)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(sdl2) >= 2.24
Provides:       bundled(stb_image) = 2.30

%description
This is a library to load images of various formats as SDL
surfaces. This library supports the BMP, PPM, PCX, GIF, JPEG, PNG,
TIFF and WEBP formats.

%package -n %lname
Summary:        Simple DirectMedia Layer 2 image loading library
Group:          System/Libraries
Provides:       SDL2_image = %version-%release

%description -n %lname
This is a library to load images of various formats as SDL
surfaces. This library supports the BMP, PPM, PCX, GIF, JPEG, PNG,
TIFF and WEBP formats.

%package devel
Summary:        Development files for the SDL2 image loader library
Group:          Development/Libraries/X11
Requires:       %lname = %version
Obsoletes:      libSDL2_image-devel < %version-%release
Provides:       libSDL2_image-devel = %version-%release

%description devel
This is a library to load images of various formats as SDL
surfaces. This library supports the BMP, PPM, PCX, GIF, JPEG, PNG,
TIFF and WEBP formats.

%package tests
Summary:        Upstream testsuite for SDL2_image
Group:          Development/Libraries/X11
Requires:       coreutils
Requires:       %lname = %version-%release
# testimage dlopens libavif, so it is not an automatic soname dependency.
# Update this when the libavif soname changes.
%if 0%{?__isa_bits} == 32
Requires:       libavif.so.16
%else
Requires:       libavif.so.16()(64bit)
%endif

%description tests
Upstream tests for the SDL2 image loading library. The test loads and
saves images in the formats the upstream suite covers. Install SDL2_image
and SDL2_image-tests and run %_libexecdir/SDL2_image-tests/run to test
the installed library.

%prep
%autosetup -p1
dos2unix *.txt
rm -rf external
autoreconf -fi

%build
# --disable-*-shared: Link, rather than dlopen.
#
%configure --disable-stb-image --disable-png-shared --disable-jpg-shared \
	--disable-tif-shared --disable-webp-shared --disable-static \
	--enable-tests --enable-installed-tests
%make_build

%install
%make_install
rm -f "%buildroot/%_libdir"/*.la

# Wrap the installed-tests metadata so the tests use the same dummy video
# driver as the build-time suite and need no display.
testmetadir="%buildroot/%_datadir/installed-tests/SDL2_image"
ls "$testmetadir"/*.test >/dev/null 2>&1 || { echo 'no .test metadata installed' >&2; exit 1; }
for f in "$testmetadir"/*.test; do
	grep -q '^Exec=' "$f" || { echo "no Exec= in $f" >&2; exit 1; }
	sed -i 's|^Exec=|Exec=env SDL_VIDEODRIVER=dummy |' "$f"
done
test -x "%buildroot/%_libexecdir/installed-tests/SDL2_image/testimage" || { echo 'testimage not installed' >&2; exit 1; }

# The documented runner for the installed tests.
install -d "%buildroot/%_libexecdir/SDL2_image-tests"
install -m 755 %SOURCE3 "%buildroot/%_libexecdir/SDL2_image-tests/run"

%ldconfig_scriptlets -n %lname

%files -n %lname
%license LICENSE.txt
%_libdir/libSDL2_image-2*.so.*

%files devel
%doc CHANGES.txt README.txt
%_includedir/SDL2/
%_libdir/libSDL2_image.so
%_libdir/cmake/
%_libdir/pkgconfig/*.pc

%files tests
%_libexecdir/SDL2_image-tests/
%_libexecdir/installed-tests/
%_datadir/installed-tests/

%changelog
