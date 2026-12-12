#
# spec file for package libavif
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


# Also update baselibs.conf if you bump the version
%global lib_soversion 16
%global lib_name libavif%{lib_soversion}
%global libargparse ee74d1b53bd680748af14e737378de57e2a0a954

# currently disabled
%bcond_with     man_pages
%bcond_with     tests
# build the upstream command line tests and ship them as libavif-tests
%bcond_without  tests_pkg

%if 0%{?sle_version} > 150400 || 0%{?suse_version} >= 1599
%ifarch aarch64 x86_64
%bcond_without  SvtAv1Enc
%else
%bcond_with     SvtAv1Enc
%endif
%endif

Name:           libavif
Version:        1.4.2
Release:        0
Summary:        Library for encoding and decoding .avif files
License:        BSD-2-Clause
URL:            https://github.com/AOMediaCodec/libavif
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        libavif-tests-run
Source2:        LICENSE.third-party
Patch0:         libavif-tests-icc-profile.patch
Source10:       https://github.com/kmurray/libargparse/archive/%{libargparse}/libargparse-%{libargparse}.tar.gz
Source99:       baselibs.conf
BuildRequires:  cmake
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(aom) >= 2.0.0
BuildRequires:  pkgconfig(dav1d)
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng) >= 1.6.32
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(libyuv)
BuildRequires:  pkgconfig(rav1e) >= 0.5.0
%if %{with SvtAv1Enc}
BuildRequires:  pkgconfig(SvtAv1Enc)
%endif
%if %{with man_pages}
BuildRequires:  pandoc
%endif
%if %{with tests}
BuildRequires:  ImageMagick
BuildRequires:  pkgconfig(gtest)
%endif
%if 0%{?suse_version} < 1600
BuildRequires:  gcc11-PIE
BuildRequires:  gcc11-c++
%else
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(libsharpyuv)
%endif

%description
This library aims to be a friendly, portable C implementation of the AV1 Image
File Format, as described here:

https://aomediacodec.github.io/av1-avif/

%package -n avif-tools
Summary:        Tools for libavif
License:        BSD-2-Clause AND MIT
Provides:       bundled(libargparse) = 20211125.ee74d1b
Provides:       libavif-tools = %{version}
Obsoletes:      libavif-tools < %{version}

%description -n avif-tools
This library aims to be a friendly, portable C implementation of the AV1 Image
File Format, as described here:

https://aomediacodec.github.io/av1-avif/

This package holds the commandline tools for libavif.

%package -n %{lib_name}
#
Summary:        Shared library from libavif

%description -n %{lib_name}
This library aims to be a friendly, portable C implementation of the AV1 Image
File Format, as described here:

https://aomediacodec.github.io/av1-avif/

This package holds the shared library for libavif.

%package -n gdk-pixbuf-loader-libavif
Summary:        AVIF image loader for GTK+ applications

%description -n gdk-pixbuf-loader-libavif
A pixbuf-loader plugin to load AVIF images in GTK+ applications.

%package devel
#
Summary:        Development files for libavif
Requires:       %{lib_name} = %{version}

%description devel
This library aims to be a friendly, portable C implementation of the AV1 Image
File Format, as described here:

https://aomediacodec.github.io/av1-avif/

This package holds the development files for libavif.

%if %{with tests_pkg}
%package tests
Summary:        Upstream command line testsuite for libavif
License:        Apache-2.0 AND BSD-2-Clause AND CC-BY-4.0 AND LicenseRef-SUSE-Permissive
Requires:       ImageMagick
Requires:       avif-tools = %{version}-%{release}
Requires:       bash
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       sed

%description tests
The upstream command line and API tests for libavif. Run
%{_libexecdir}/libavif-tests/run to test the installed avifenc, avifdec,
avifgainmaputil and libavif.
%endif

%prep
%autosetup -p1

mkdir ext/libargparse
tar -xf %{SOURCE10} --strip-components=1 -C ext/libargparse
sed -e 's/VERSION 3\.9/VERSION 3.10/' -i ext/libargparse/CMakeLists.txt

%build
%define __builder ninja
%cmake \
%if 0%{?suse_version} < 1600
	-DCMAKE_C_COMPILER=gcc-11	\
	-DCMAKE_CXX_COMPILER=g++-11	\
	-DAVIF_LIBSHARPYUV:BOOL=OFF	\
%else
	-DAVIF_LIBSHARPYUV=SYSTEM	\
%endif
%if %{with SvtAv1Enc}
	-DAVIF_CODEC_SVT=SYSTEM		\
%endif
%if %{with man_pages}
	-DAVIF_BUILD_MAN_PAGES:BOOL=ON	\
%endif
%if %{with tests}
	-DAVIF_BUILD_TESTS:BOOL=ON	\
	-DAVIF_GTEST=SYSTEM		\
%endif
%if %{with tests_pkg}
	-DAVIF_BUILD_TESTS:BOOL=ON	\
	-DCMAKE_SKIP_BUILD_RPATH:BOOL=ON	\
%endif
	-DAVIF_CODEC_AOM=SYSTEM		\
	-DAVIF_CODEC_DAV1D=SYSTEM	\
	-DAVIF_CODEC_RAV1E=SYSTEM	\
	-DAVIF_JPEG=SYSTEM		\
	-DAVIF_LIBXML2=SYSTEM		\
	-DAVIF_LIBYUV=SYSTEM		\
	-DAVIF_ZLIBPNG=SYSTEM		\
	-DAVIF_BUILD_APPS:BOOL=ON	\
	-DAVIF_BUILD_EXAMPLES:BOOL=ON	\
	-DAVIF_BUILD_GDK_PIXBUF:BOOL=ON
%cmake_build

%install
%cmake_install
%if %{with tests_pkg}
install -d %{buildroot}%{_libexecdir}/libavif-tests/bin
install -d %{buildroot}%{_libexecdir}/libavif-tests/tools
install -d %{buildroot}%{_libexecdir}/libavif-tests/scripts
for t in aviftest avifyuv; do
    test -x "build/tests/$t" || { echo "libavif-tests: missing built test $t" >&2; exit 1; }
    install -m 0755 "build/tests/$t" %{buildroot}%{_libexecdir}/libavif-tests/bin/$t
done
test -x "build/tests/are_images_equal" || { echo "libavif-tests: missing are_images_equal" >&2; exit 1; }
install -m 0755 "build/tests/are_images_equal" %{buildroot}%{_libexecdir}/libavif-tests/tools/are_images_equal
for s in \
    cmd_test_common.sh \
    test_cmd.sh \
    test_cmd_animation.sh \
    test_cmd_depth_extension.sh \
    test_cmd_grid.sh \
    test_cmd_lossless.sh \
    test_cmd_metadata.sh \
    test_cmd_progressive.sh \
    test_cmd_stdin.sh \
    test_cmd_targetsize.sh \
    test_cmd_transform.sh \
    test_cmd_icc_profile.sh \
    test_cmd_avifgainmaputil.sh
do
    test -f "tests/$s" || { echo "libavif-tests: missing test script $s" >&2; exit 1; }
    install -m 0755 "tests/$s" %{buildroot}%{_libexecdir}/libavif-tests/scripts/$s
done
cp -a tests/data %{buildroot}%{_libexecdir}/libavif-tests/data
# data/sources and goldens are not read by the installed tests
rm -rf %{buildroot}%{_libexecdir}/libavif-tests/data/sources \
       %{buildroot}%{_libexecdir}/libavif-tests/data/goldens
# aviftest reads data/io; keep the freely redistributable Kodak inputs and
# drop the CC-BY-3.0 cosmos frame, which only the gtest suite uses
rm -f %{buildroot}%{_libexecdir}/libavif-tests/data/io/cosmos1650_yuv444_10bpc_p3pq.avif
# large fixtures used only by the gtest suite, which is not shipped
rm -f %{buildroot}%{_libexecdir}/libavif-tests/data/dog_exif_extended_xmp_icc.jpg \
      %{buildroot}%{_libexecdir}/libavif-tests/data/cosmos1650_yuv444_10bpc_p3pq.y4m
# these fixtures are CC-BY-NC-2.5 and cannot be shipped
rm -f %{buildroot}%{_libexecdir}/libavif-tests/data/ArcTriomphe-*.png \
      %{buildroot}%{_libexecdir}/libavif-tests/data/ffffcc-*.png \
      %{buildroot}%{_libexecdir}/libavif-tests/data/ffffff-*.png \
      %{buildroot}%{_libexecdir}/libavif-tests/data/arc_triomphe_*.avif
# keep the test programs out of an extra debuginfo subpackage
strip --strip-unneeded %{buildroot}%{_libexecdir}/libavif-tests/bin/* \
      %{buildroot}%{_libexecdir}/libavif-tests/tools/*
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/libavif-tests/run
runner=%{buildroot}%{_libexecdir}/libavif-tests/run
grep -q '@BINDIR@' "$runner" || { echo "libavif-tests: @BINDIR@ missing in run" >&2; exit 1; }
grep -q '@LIBDIR@' "$runner" || { echo "libavif-tests: @LIBDIR@ missing in run" >&2; exit 1; }
sed -i -e 's|@BINDIR@|%{_bindir}|g' -e 's|@LIBDIR@|%{_libdir}|g' "$runner"
install -d %{buildroot}%{_datadir}/licenses/libavif-tests
install -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/licenses/libavif-tests/LICENSE.third-party
%endif

%check
export PATH=%{buildroot}%{_bindir}:$PATH
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}:$LD_LIBRARY_PATH
avifdec --version
avifenc --version
%if %{with tests}
%ctest --parallel 1 --timeout 60 --verbose
%endif

%ldconfig_scriptlets -n %{lib_name}

%files -n %{lib_name}
%license LICENSE
%{_libdir}/libavif.so.%{lib_soversion}*

%files devel
%license LICENSE
%{_libdir}/libavif.so
%{_includedir}/avif/
%{_libdir}/cmake/libavif/
%{_libdir}/pkgconfig/libavif.pc

%files -n avif-tools
%doc CHANGELOG.md README.md SECURITY.md
%license LICENSE ext/libargparse/LICENSE.md
%{_bindir}/avifdec
%{_bindir}/avifenc
%{_bindir}/avifgainmaputil
%if %{with man_pages}
%{_mandir}/man1/avifdec.1%{?ext_man}
%{_mandir}/man1/avifenc.1%{?ext_man}
%else
%doc doc/avifdec.1.md doc/avifenc.1.md
%endif

%files -n gdk-pixbuf-loader-libavif
%license LICENSE
%{_libdir}/gdk-pixbuf-2.0/*/loaders/libpixbufloader-avif.so
%dir %{_datadir}/thumbnailers
%{_datadir}/thumbnailers/avif.thumbnailer

%if %{with tests_pkg}
%files tests
%license LICENSE
%license %{_datadir}/licenses/libavif-tests/LICENSE.third-party
%{_libexecdir}/libavif-tests
%endif

%changelog
