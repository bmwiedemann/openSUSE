#
# spec file for package sfml3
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


%define so_ver -3_1
Name:           sfml3
Version:        3.1.0
Release:        0
Summary:        SFML is a simple, fast, cross-platform and object-oriented multimedia API
License:        Apache-2.0 AND Zlib
Source0:        https://github.com/SFML/SFML/archive/refs/tags/3.1.0.tar.gz
# No system package, vendored like upstream's git FetchContent (offline build):
# https://github.com/Tehreer/SheenBidi/archive/refs/tags/v3.0.0.tar.gz
Source1:        SheenBidi-3.0.0.tar.gz
# Same Catch2 release the upstream test suite fetches with FetchContent,
# vendored so the test build works offline.
Source2:        https://github.com/catchorg/Catch2/archive/refs/tags/v3.9.1.tar.gz#/Catch2-3.9.1.tar.gz
Source3:        sfml3-tests-run
Source4:        %{name}-rpmlintrc
BuildRequires:  cmake
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  gcc-c++ >= 9
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(flac)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(libssh2)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(mbedtls)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(pthread-stubs)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(vorbisenc)
BuildRequires:  pkgconfig(vorbisfile)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcursor)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(xrandr)

%description
SFML is a simple, fast, cross-platform and object-oriented multimedia API.
It provides access to windowing, graphics, audio and network.
It is written in C++, and has bindings for various languages such as C, .Net, Ruby, Python.

%package -n lib%{name}%{so_ver}
Summary:        Free multimedia C++ API

%description -n lib%{name}%{so_ver}
SFML is a multimedia API that provides access to graphics, input,
audio, etc., and may be seen as an object-oriented alternative to
SDL. It can be used as a minimal windowing system to interface with
OpenGL, or as a multimedia library for building games and interactive
programs.

%package devel
Summary:        SFML development files
Requires:       lib%{name}%{so_ver} = %{version}
Requires:       pkgconfig(gl)
# Conflict with other SFML versions (same include files)
Conflicts:      sfml-devel
Conflicts:      pkgconfig(sfml-all)
Conflicts:      pkgconfig(sfml-audio)
Conflicts:      pkgconfig(sfml-graphics)
Conflicts:      pkgconfig(sfml-network)
Conflicts:      pkgconfig(sfml-system)
Conflicts:      pkgconfig(sfml-window)

%description devel
SFML is a C++ multimedia API that provides low- and high-level
access to graphics, input, audio, etc., and may be seen as an
object-oriented alternative to SDL. SFML can be used as a minimal
windowing system to interface with OpenGL, or as a multimedia library
for building games or interactive programs.

This subpackage provides the header files needed to build SFML
programs.

%package tests
Summary:        Upstream test suite for SFML
License:        BSL-1.0 AND Zlib
Requires:       coreutils
Requires:       grep
Requires:       lib%{name}%{so_ver} = %{version}-%{release}
Requires:       sed

%description tests
The upstream SFML test suite for the installed libraries. Run
%{_libexecdir}/sfml3-tests/run to execute it and print a summary.

%prep
%setup -q -n SFML-%{version} -a 1 -a 2
# Apply upstream tools/sheenbidi/PatchSheenBidi.cmake by hand, its
# FetchContent PATCH_COMMAND is skipped for a local source dir, and drop
# its install rules (everything below "Install Configuration") so the
# vendored copy installs nothing
sed -i -e 's/^add_library(SheenBidi$/add_library(SheenBidi OBJECT/' -e '/^# Install Configuration/,$d' SheenBidi-3.0.0/CMakeLists.txt
# Build the vendored Catch2 statically so the -tests subpackage ships no
# private shared libraries and no generic libCatch2 soname.
sed -i -e 's/^add_library(Catch2 ${ALL_FILES})/add_library(Catch2 STATIC ${ALL_FILES})/' \
       -e 's/^add_library(Catch2WithMain$/add_library(Catch2WithMain STATIC/' \
       Catch2-3.9.1/src/CMakeLists.txt

%build
# Strip the build source prefix from the test and Catch2 compiles only, so
# their __FILE__ strings and DWARF records carry no absolute build path while
# the main library records (and debugsource) stay unchanged.  The build
# subdirectories are mapped too so their compile directories add no tree
# directory to sfml3-debugsource.
export CXXFLAGS="${CXXFLAGS:-%{optflags}} -ffile-prefix-map=%{_builddir}/SFML-%{version}/test/=test/ -ffile-prefix-map=%{_builddir}/SFML-%{version}/Catch2-3.9.1/=Catch2-3.9.1/ -ffile-prefix-map=%{_builddir}/SFML-%{version}/build/test=build/test -ffile-prefix-map=%{_builddir}/SFML-%{version}/build/_deps=build/_deps"
%cmake -DSFML_INSTALL_PKGCONFIG_FILES=TRUE \
       -DCMAKE_BUILD_TYPE=RelWithDebInfo \
       -DSFML_BUILD_TEST_SUITE=ON \
       -DSFML_RUN_DISPLAY_TESTS=OFF \
       -DSFML_RUN_AUDIO_DEVICE_TESTS=OFF \
       -DCMAKE_SKIP_BUILD_RPATH=ON \
       -DCMAKE_CATCH_DISCOVER_TESTS_DISCOVERY_MODE=PRE_TEST \
       -DFETCHCONTENT_SOURCE_DIR_SHEENBIDI:PATH=%{_builddir}/SFML-%{version}/SheenBidi-3.0.0 \
       -DFETCHCONTENT_SOURCE_DIR_CATCH2:PATH=%{_builddir}/SFML-%{version}/Catch2-3.9.1
%cmake_build

%install
%cmake_install

install -d %{buildroot}%{_libexecdir}/sfml3-tests/bin
for m in system window graphics network audio; do
  b=%{_builddir}/SFML-%{version}/build/bin/test-sfml-$m
  [ -x "$b" ] || { echo "missing test binary $b" >&2; exit 1; }
  install -m 0755 "$b" %{buildroot}%{_libexecdir}/sfml3-tests/bin/
done

for d in System Graphics Audio; do
  install -d %{buildroot}%{_libexecdir}/sfml3-tests/data/$d
  for f in %{_builddir}/SFML-%{version}/test/$d/*; do
    case "$f" in
      *.cpp|*CMakeLists.txt) continue ;;
    esac
    [ -f "$f" ] || continue
    install -m 0644 "$f" %{buildroot}%{_libexecdir}/sfml3-tests/data/$d/
  done
done
[ -f %{buildroot}%{_libexecdir}/sfml3-tests/data/Graphics/tuffy.ttf ] || {
  echo "missing Graphics test data" >&2; exit 1; }
[ -f %{buildroot}%{_libexecdir}/sfml3-tests/data/System/test.txt ] || {
  echo "missing System test data" >&2; exit 1; }

install -d %{buildroot}%{_libexecdir}/sfml3-tests
install -m 0755 %{SOURCE3} %{buildroot}%{_libexecdir}/sfml3-tests/run
grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/sfml3-tests/run || {
  echo "runner placeholder @LIBDIR@ missing" >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|' %{buildroot}%{_libexecdir}/sfml3-tests/run
install -d %{buildroot}%{_licensedir}/%{name}-tests
install -m 0644 %{_builddir}/SFML-%{version}/Catch2-3.9.1/LICENSE.txt \
  %{buildroot}%{_licensedir}/%{name}-tests/Catch2-LICENSE.txt
%fdupes %{buildroot}%{_libexecdir}/sfml3-tests/data

%ldconfig_scriptlets -n lib%{name}%{so_ver}

%files -n lib%{name}%{so_ver}
%license license.md SheenBidi-3.0.0/LICENSE
%{_libdir}/libsfml-*.so.*

%files devel
%{_includedir}/SFML
%{_libdir}/libsfml-*.so
%{_libdir}/pkgconfig/sfml-*.pc
%{_libdir}/cmake/SFML
%{_docdir}/*

%files tests
%license license.md
%license %{_licensedir}/%{name}-tests/Catch2-LICENSE.txt
%{_libexecdir}/sfml3-tests/

%changelog
