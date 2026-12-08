#
# spec file for package globulation2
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


Name:           globulation2
Version:        0.11.7.0
Release:        0
Summary:        Real-time strategy game with automatic unit task assignment
License:        GPL-3.0-or-later
Group:          Amusements/Games/Strategy/Real Time
URL:            https://globulation2.org/
Source0:        https://github.com/Globulation2/glob2/releases/download/v%{version}/glob2-%{version}.tar.gz
Source1:        https://storage.googleapis.com/downloads.webmproject.org/releases/webp/libwebp-1.6.0.tar.gz
Source2:        https://files.pythonhosted.org/packages/18/5d/3bf57dcd21979b887f014ea83c24ae194cfcd12b9e0fda66b957c69d1fca/setuptools-80.9.0.tar.gz
Source3:        https://files.pythonhosted.org/packages/a5/98/9118a0659646f1628c592ef9bb48e0056efa6bf27c951fd12a178e0136fb/pybind11-3.0.2.tar.gz
Source4:        https://files.pythonhosted.org/packages/8c/21/c2bcdd5906101a30244eaffc1b6e6ce71a31bd0742a01eb89e660ebfac2d/pillow-12.2.0.tar.gz
Patch0:         system-ffmpeg.patch
Patch1:         etcpak-portability.patch
BuildRequires:  boost-devel
BuildRequires:  cmake
BuildRequires:  fish
BuildRequires:  gcc-c++
BuildRequires:  libjpeg-devel
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  python313-devel
BuildRequires:  python313-pip
BuildRequires:  python313-wheel
BuildRequires:  pkgconfig(fribidi)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glu)
BuildRequires:  pkgconfig(libavcodec) >= 61
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(epoxy)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(libswscale)
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(opusfile)
BuildRequires:  pkgconfig(portaudio-2.0)
BuildRequires:  pkgconfig(sdl3)
BuildRequires:  pkgconfig(sdl3-image)
BuildRequires:  pkgconfig(sdl3-net)
BuildRequires:  pkgconfig(sdl3-ttf)
BuildRequires:  pkgconfig(speex)
BuildRequires:  pkgconfig(zlib)

%description
Globulation 2 is a real-time strategy game in which units choose tasks
according to the player's priorities. It includes computer opponents,
multiplayer, campaigns, and a map editor.

%prep
%autosetup -n glob2-%{version} -p1

%build
python3.13 tools/build_asset_encoder.py build --sources "%{_sourcedir}" --output "$PWD/asset-encoder"
export GLOB2_ASSET_ENCODER_PYTHON="$PWD/asset-encoder/venv/bin/python"
cmake -S . -B build -G Ninja \
    -DCMAKE_INSTALL_PREFIX=%{_prefix} -DGLOB2_BINDIR=%{_bindir} \
    -DGLOB2_INSTALLDIR=%{_datadir} -DGLOB2_DATADIR=%{_datadir} \
    -DGLOB2_BUILD_ARGS="release=1 retain_symbols=1 optimized_assets=0 sprite_packing=legacy recording_codec=vp9" \
    -DGLOB2_CXXFLAGS="%{optflags}" -DGLOB2_LINKFLAGS="%{?build_ldflags}" \
    -DGLOB2_SHIPPING=ON -DGLOB2_SYSTEM_FFMPEG=ON
cmake --build build --target glob2 --parallel %{?_smp_build_ncpus}%{!?_smp_build_ncpus:2}

%install
export GLOB2_ASSET_ENCODER_PYTHON="$PWD/asset-encoder/venv/bin/python"
DESTDIR=%{buildroot} cmake --install build

%files
%license COPYING
%doc README.md
%{_bindir}/glob2
%{_datadir}/glob2/
%{_datadir}/applications/org.globulation2.Globulation2.desktop
%{_datadir}/metainfo/org.globulation2.Globulation2.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/glob2.png
%{_mandir}/man6/glob2.6%{?ext_man}
%{_datadir}/bash-completion/completions/glob2
%{_datadir}/fish/vendor_completions.d/glob2.fish
%{_datadir}/zsh/site-functions/_glob2

%changelog
