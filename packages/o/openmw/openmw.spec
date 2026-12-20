#
# spec file for package openmw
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


%bcond_with use_git_version

%if %{with use_git_version}
%define min_cmake_version 3.28
%define openmw_commit ed60b8c351a0f0b6a71ad19aae019b800bdd1832
%define glm_version 1.0.1
%define autosetup_unpack_dir %{name}-%{openmw_commit}
%if 0%{?suse_version} >= 1699
# only Tumbleweed has glm-dev >= 1.0.1
%bcond_without use_system_glm
%else
%bcond_with use_system_glm
%endif
%else
%define min_cmake_version 3.16
%define autosetup_unpack_dir %{name}-%{name}-%{archive_ver}
%endif

# The first boost version that supports C++ 20 is v1.69
%define min_boost_version 1.69
# RCs have archive_ver different than version
%define archive_ver 52-rc4
# commits / versions below are the one used in extern/CMakeLists.txt for vendored libs
%define osg_commit e568aace1e62de021df9955c62429cbe55516fd3
%define recastnavigation_commit 03259f3287ff8330f0d66fcd98d022edddffaa97
# used for components tests. Commit is the one used in apps/components_tests/CMakeLists.txt
%define omwgame_commit 8966dab24692555eec720c854fb0f73d108070cd
# MyGUI version referenced in extern/CMakeLists.txt. Newer versions are not guaranteed to compile
%define mygui_version 3.4.3

%bcond_with use_system_mygui
%bcond_with use_system_osg
%bcond_with use_system_recastnavigation
%ifarch %{ix86}
# disable tests on x86 as a handful of them fail, assuming 64-bit arch
# upstream does not officially support 32-bit, although in my testing it builds and runs fine
%bcond_with run_tests
%else
%bcond_without run_tests
%endif

Name:           openmw
Version:        0.52rc4
Release:        0
Summary:        Open-world RPG game engine that supports playing Morrowind
# Licenses for openmw and bundled libraries in this order:
# openmw AND OpenSceneGraph AND miscellaneous extern code AND bundled fonts
License:        GPL-3.0-only AND LGPL-2.1-only WITH WxWindows-exception-3.1 AND MIT AND OFL-1.1-RFN
URL:            https://www.openmw.org
%if %{with use_git_version}
Source:         https://github.com/OpenMW/openmw/archive/%{openmw_commit}.tar.gz#/openmw-%{openmw_commit}.tar.gz
Source3:        https://github.com/g-truc/glm/archive/refs/tags/%{glm_version}.tar.gz#/glm-%{glm_version}.tar.gz
%else
Source:         https://github.com/OpenMW/openmw/archive/refs/tags/%{name}-%{archive_ver}.tar.gz
%endif
Source1:        https://github.com/OpenMW/osg/archive/%{osg_commit}.tar.gz#/osg.tar.gz
Source2:        https://github.com/OpenMW/recastnavigation/archive/%{recastnavigation_commit}.tar.gz#/recastnavigation.tar.gz
%if %{without use_system_mygui}
Source4:        https://github.com/MyGUI/mygui/archive/refs/tags/MyGUI%{mygui_version}.tar.gz
%endif
Source10:       https://gitlab.com/OpenMW/example-suite/-/raw/%{omwgame_commit}/data/template.omwgame
Source11:       %{name}.rpmlintrc
BuildRequires:  cmake >= %{min_cmake_version}
BuildRequires:  fdupes
BuildRequires:  libboost_filesystem-devel >= %{min_boost_version}
BuildRequires:  libboost_headers-devel >= %{min_boost_version}
BuildRequires:  libboost_iostreams-devel >= %{min_boost_version}
BuildRequires:  libboost_program_options-devel >= %{min_boost_version}
BuildRequires:  libboost_regex-devel >= %{min_boost_version}
BuildRequires:  pkgconfig
BuildRequires:  cmake(Bullet) >= 2.83.0
BuildRequires:  cmake(OpenAL)
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6Linguist)
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6OpenGLWidgets)
BuildRequires:  cmake(Qt6Svg)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(lz4)
BuildRequires:  cmake(sdl2)
BuildRequires:  cmake(yaml-cpp)
BuildRequires:  pkgconfig(fontconfig)
# needed on aarch64 for some reason, to pull Mesa-libGL-devel
BuildRequires:  pkgconfig(gl)
%if %{with use_git_version} && %{with use_system_glm}
BuildRequires:  pkgconfig(glm) >= %{glm_version}
%endif
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
BuildRequires:  pkgconfig(libunshield)
BuildRequires:  pkgconfig(luajit)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(tinyxml)
%if %{with run_tests}
BuildRequires:  gmock >= 1.10
BuildRequires:  gtest >= 1.10
%endif
%if 0%{?suse_version} >= 1699
# Tumbleweed. Will use whatever current version of ffmpeg-?-mini-devel providing 'pkgconfig(libav*)'
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
BuildRequires:  pkgconfig(libswresample)
BuildRequires:  pkgconfig(libswscale)
%else
# Leap 16 and 16.1. Cannot use pkgconfig(libav*) resolving to ffmpeg-7-mini-devel
# as it makes one of the audio test in openmw-tests fail
BuildRequires:  ffmpeg-7-libavcodec-devel
BuildRequires:  ffmpeg-7-libavformat-devel
BuildRequires:  ffmpeg-7-libavutil-devel
BuildRequires:  ffmpeg-7-libswresample-devel
BuildRequires:  ffmpeg-7-libswscale-devel
%endif
%if %{with use_system_osg}
BuildRequires:  pkgconfig(openscenegraph) >= 3.2
Requires:       OpenSceneGraph-plugin-collada
Requires:       OpenSceneGraph-plugins
%else
BuildRequires:  collada-dom-devel
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(xinerama)
Provides:       bundled(OpenSceneGraph-OpenMW) = 3.6
%endif
%if %{with use_system_recastnavigation}
BuildRequires:  cmake(recastnavigation) >= 1.6.0
%else
Provides:       bundled(recastnavigation) = 1.6
%endif
%if %{with use_system_mygui}
BuildRequires:  (pkgconfig(MYGUI) >= 3.2.1 and pkgconfig(MYGUI) <= %{mygui_version})
%else
Provides:       bundled(MyGUI) = %{mygui_version}
%endif

%description
OpenMW is an open-source open-world RPG game engine that supports
playing Morrowind by Bethesda Softworks.
You need to own the game for OpenMW to play Morrowind.
OpenMW also comes with OpenMW-CS, a replacement for Bethesda's Construction Set.

%prep
%autosetup -p1 -n %{autosetup_unpack_dir}

%if %{without use_system_osg}
if ! grep %{osg_commit} extern/CMakeLists.txt > /dev/null; then
    echo "osg_commit does not match the commit in extern/CMakeLists.txt"
    exit 1
fi
tar xf %{SOURCE1} -C %{_builddir}
%endif

%if %{without use_system_recastnavigation}
if ! grep %{recastnavigation_commit} extern/CMakeLists.txt > /dev/null; then
    echo "recastnavigation_commit does not match the commit in extern/CMakeLists.txt"
    exit 1
fi
tar xf %{SOURCE2} -C %{_builddir}
%endif

%if %{with use_git_version} && %{without use_system_glm}
if ! grep "https://github.com/g-truc/glm/archive/refs/tags/%{glm_version}.tar.gz" extern/CMakeLists.txt > /dev/null; then
    echo "glm_version does not match the version in extern/CMakeLists.txt"
    exit 1
fi
tar xf %{SOURCE3} -C %{_builddir}
%endif

%if %{without use_system_mygui}
if ! grep "https://github.com/MyGUI/mygui/archive/refs/tags/MyGUI%{mygui_version}" extern/CMakeLists.txt > /dev/null; then
    echo "mygui_version does not match the version in extern/CMakeLists.txt"
    exit 1
fi
tar xf %{SOURCE4} -C %{_builddir}
%endif

%if %{with run_tests}
if ! grep %{omwgame_commit} apps/components_tests/CMakeLists.txt > /dev/null; then
    echo "omwgame_commit does not match the commit in apps/components_tests/CMakeLists.txt"
    exit 1
fi
%if %{without use_git_version}
# removed hard-coded download of template.omwgame used for components tests
sed -i '133,137d' apps/components_tests/CMakeLists.txt
%endif
%endif

cp files/data/fonts/*FontLicense.txt .

%build

%cmake \
       -DCMAKE_INSTALL_SYSCONFDIR=%{_sysconfdir} \
       -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
%if %{without use_system_osg}
       -DFETCHCONTENT_SOURCE_DIR_OSG=%{_builddir}/osg-%{osg_commit} \
       -DOPENMW_USE_SYSTEM_OSG=OFF \
%else
       -DOPENMW_USE_SYSTEM_OSG=ON \
%endif
%if %{without use_system_recastnavigation}
       -DFETCHCONTENT_SOURCE_DIR_RECASTNAVIGATION=%{_builddir}/recastnavigation-%{recastnavigation_commit} \
       -DOPENMW_USE_SYSTEM_RECASTNAVIGATION=OFF \
%else
       -DOPENMW_USE_SYSTEM_RECASTNAVIGATION=ON \
%endif
%if %{with use_git_version} && %{with use_system_glm}
       -DOPENMW_USE_SYSTEM_GLM=ON \
%else
       -DFETCHCONTENT_SOURCE_DIR_GLM=%{_builddir}/glm-%{glm_version} \
%endif
%if %{without use_system_mygui}
       -DOPENMW_USE_SYSTEM_MYGUI=OFF \
       -DFETCHCONTENT_SOURCE_DIR_MYGUI=%{_builddir}/mygui-MyGUI%{mygui_version} \
%endif
%if %{with run_tests}
%if %{with use_git_version}
       -DTEMPLATE_OMWGAME_URL=file://%{SOURCE10} \
%endif
       -DBUILD_OPENMW_TESTS=ON \
       -DBUILD_OPENCS_TESTS=ON \
       -DBUILD_COMPONENTS_TESTS=ON \
       -DOPENMW_USE_SYSTEM_GOOGLETEST=ON \
%endif
       -DUSE_SYSTEM_TINYXML=ON

%if %{with run_tests} && %{without use_git_version}
test_data_dir=apps/components_tests/data
mkdir -p "$test_data_dir"
cp %{SOURCE10} "$test_data_dir"
%endif

%cmake_build

%install
%cmake_install

## Install data
cp -pr files/launcher %{buildroot}%{_datadir}/%{name}/resources/ || exit 1

## Install docs
rm -f manual/opencs/.gitignore
rm -Rf %{buildroot}%{_datadir}/licenses/%{name}
rm %{buildroot}%{_defaultdocdir}/%{name}/LICENSE.txt

## fix location of appdata
mkdir -p %{buildroot}/%{_datadir}/appdata
mv %{buildroot}/%{_datadir}/metainfo/* %{buildroot}/%{_datadir}/appdata/
rm -Rf %{buildroot}/%{_datadir}/metainfo

%fdupes %{buildroot}%{_datadir}

%if %{with run_tests}
%check
# run OpenMW's provided tests
cd %{__builddir}
./components-tests
./%{name}-tests
./%{name}-cs-tests
%endif

%files
%license LICENSE DejaVuFontLicense.txt DemonicLettersFontLicense.txt MysticCardsFontLicense.txt
%doc README.md CHANGELOG.md AUTHORS.md

%doc manual/opencs/*
%{_bindir}/%{name}-cs

%dir %{_datadir}/%{name}
%dir %{_sysconfdir}/%{name}
%{_datadir}/pixmaps/*.png
%{_datadir}/applications/*.desktop
%{_datadir}/%{name}/*
%dir %{_datadir}/appdata
%{_datadir}/appdata/openmw.appdata.xml
%{_sysconfdir}/%{name}/openmw.cfg
%{_sysconfdir}/%{name}/gamecontrollerdb.txt
%{_sysconfdir}/%{name}/defaults.bin
%{_sysconfdir}/%{name}/defaults-cs.bin
%{_bindir}/bsatool
%{_bindir}/esmtool
%{_bindir}/niftest
%{_bindir}/%{name}
%{_bindir}/%{name}-bulletobjecttool
%{_bindir}/%{name}-essimporter
%{_bindir}/%{name}-iniimporter
%{_bindir}/%{name}-launcher
%{_bindir}/%{name}-navmeshtool
%{_bindir}/%{name}-wizard

%changelog
