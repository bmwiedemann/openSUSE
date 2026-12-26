#
# spec file for package MyGUI
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2014 B1 Systems GmbH, Vohburg, Germany.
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


%define capname MYGUI
%define _sover  3_5_3
%global _lto_cflags %{?_lto_cflags} -ffat-lto-objects
Name:           MyGUI
Version:        3.5.3
Release:        0
Summary:        A GUI library for Ogre Rendering Engine
License:        MIT
URL:            https://mygui.info/
Source:         https://github.com/MyGUI/mygui/archive/v%{version}.tar.gz#/MyGUI%{version}.tar.gz
Source1:        %{name}.png
# UTF8-CPP v4.1.1 (exact version pinned by upstream CMake): not packaged in
# Factory, so vendored and fed to the build via FETCHCONTENT_SOURCE_DIR_UTFCPP
# to keep the build offline. Drop once utf8cpp lands in Factory and switch to
# -DMYGUI_USE_SYSTEM_UTF8CPP=ON plus BuildRequires: utf8cpp-devel.
Source2:        utf8cpp-4.1.1.tar.gz
Source99:       %{name}-rpmlintrc
Patch0:         MyGUI-tools-keep-working-directory.patch
BuildRequires:  cmake
BuildRequires:  dejavu
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  graphviz
BuildRequires:  ogre-devel
BuildRequires:  pkgconfig
BuildRequires:  update-desktop-files
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(pugixml)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(zlib)
Requires:       dejavu-fonts

%description
MyGUI is a library for creating Graphical User Interfaces (GUIs)
for games and 3D applications.

MyGUI has overlays for text and for simple rectangles, allowing
uniting them in one batch.

All resources and settings are described in XML files. It is possible to
load resources like fonts, cursors, images, skins, etc. Forms
(layouts) via dynamically by using XML files.

This package contains ImageSetViewer and LayoutEditor.

%package demo
Summary:        Some demo applications for MyGUI
Requires:       %{name} = %{version}

%description demo
MyGUI is a library for creating Graphical User Interfaces (GUIs)
for games and 3D applications.

This package contains some demo applications for package MyGUI.

%package -n libMyGUIEngine%{_sover}
Summary:        Shared library for MyGUI

%description -n libMyGUIEngine%{_sover}
MyGUI is a library for creating Graphical User Interfaces (GUIs)
for games and 3D applications.

This package contains the shared library for package MyGUI.

%package tools
Summary:        Tools applications for MyGUI
Requires:       %{name} = %{version}

%description tools
MyGUI is a library for creating Graphical User Interfaces (GUIs)
for games and 3D applications.

This package contains tools applications for package MyGUI.

%package devel
Summary:        Development files for MyGUI
Requires:       %{name} = %{version}
Requires:       libMyGUIEngine%{_sover} = %{version}
Requires:       ogre-devel
Requires:       pkgconfig
Requires:       pkgconfig(freetype2)
Requires:       pkgconfig(pugixml)

%description devel
MyGUI is a library for creating Graphical User Interfaces (GUIs)
for games and 3D applications.

This subpackage contains libraries and header files for developing
applications that want to make use of MyGUI.

%package devel-doc
Summary:        Development documentation for MyGUI
BuildArch:      noarch

%description devel-doc
MyGUI is a library for creating Graphical User Interfaces (GUIs)
for games and 3D applications.

This subpackage contains the development documentation for MyGUI.

%prep
%setup -q -n mygui-%{version}
%autopatch -p1
# vendor the upstream-pinned utf8cpp for the offline build (see Source2)
tar xzf %{SOURCE2}

%build
%cmake \
  -DMYGUI_USE_FREETYPE=ON \
  -DMYGUI_INSTALL_TOOLS=ON \
  -DMYGUI_INSTALL_DEMOS=ON \
  -DMYGUI_RENDERSYSTEM=3 \
  -DMYGUI_BUILD_RENDERSYSTEMS=3 \
  -DMYGUI_USE_SYSTEM_PUGIXML=ON \
  -DFETCHCONTENT_SOURCE_DIR_UTFCPP=%{_builddir}/mygui-%{version}/utfcpp-4.1.1 \
  -DMYGUI_BUILD_DOCS=ON \
  -DMYGUI_BUILD_UNITTESTS=OFF \
  -DOGRE_CONFIG_DIR=%{_datadir}/OGRE \
  -DCMAKE_SKIP_RPATH=ON \
  -DCMAKE_BUILD_TYPE=release
# -DMYGUI_DONT_USE_OBSOLETE is intentionally off (upstream default): the sole
# consumer openmw still uses the compat overloads (e.g. the 3-arg
# ILayerNode::addToRenderItem).

%cmake_build
cmake --build . --target api-docs
# the api-docs target writes into the build dir; relocate so %%doc picks it up
cp -r Docs/html ../Docs/html

%install
%cmake_install

# the apps look for plugins.cfg and resources.xml next to their executable
mkdir -p %{buildroot}%{_libexecdir}/%{name}
mv %{buildroot}%{_bindir}/* %{buildroot}%{_libexecdir}/%{name}/
sed -i -e 's|>\.\./share/|>%{_datadir}/|' %{buildroot}%{_libexecdir}/%{name}/resources.xml
pushd %{buildroot}%{_libexecdir}/%{name}
  # OGRE's plugins.cfg is an update-alternatives symlink: ship the file
  # of the OGRE version the apps are linked against
  if [ -L plugins.cfg ]; then
    cp --remove-destination "$(readlink -f plugins.cfg)" plugins.cfg
  fi
  for i in Demo_* FontConverter FontEditor ImageEditor LayoutEditor SkinEditor; do
    # prefix demos to avoid duplicate names with other packages
    case $i in Demo_*) n=%{name}-$i ;; *) n=$i ;; esac
    ln -s %{_libexecdir}/%{name}/$i %{buildroot}%{_bindir}/$n
  done
popd

# wrapper-script for binaries
cat > %{name}.sh <<EOF
#!/bin/bash
if [[ -z "\$1" ]]; then
  echo "missing parameter..."
  echo ""
  echo "usage:"
  echo "\$0 LayoutEditor"
  echo "\$0 SkinEditor"
  echo "\$0 ImageEditor"
  echo "\$0 FontEditor"
  echo ""
  echo "or one of the installed demo applications:"
  ls -1 %{_bindir}/%{name}-Demo_* | sed -e 's|%{_bindir}/||g'
  exit 1
fi

# Ogre.log and the tools' settings go to the working directory
mkdir -p \$HOME/.%{name}
cd \$HOME/.%{name}
exec "%{_bindir}/\$1"
EOF
install -m 755 -t %{buildroot}%{_bindir} %{name}.sh

# use system fonts
pushd %{buildroot}%{_datadir}/%{capname}/Media/MyGUI_Media
  ln -sf %{_datadir}/fonts/truetype/DejaVuSans.ttf .
  ln -sf %{_datadir}/fonts/truetype/DejaVuSans-ExtraLight.ttf .
popd

# icon
install -D -m 644 -t %{buildroot}%{_datadir}/pixmaps %{SOURCE1}

# menu-entries
for i in FontEditor ImageEditor LayoutEditor SkinEditor; do
  cat > $i.desktop << EOF
[Desktop Entry]
Name=MyGUI $i
GenericName=MyGUI $i
Comment=%{name} $i
Exec=%{name}.sh $i
Icon=%{name}
Terminal=false
Type=Application
EOF
  %suse_update_desktop_file -i $i Development GUIDesigner
done

# remove unwanted files (UnitTests are already excluded from install by
# upstream's Media/CMakeLists.txt)
rm -r %{buildroot}%{_datadir}/%{capname}/Media/Wrapper/WrapperBaseApp

# per subpackage: a link into Media/Tools breaks MyGUI and MyGUI-demo
%fdupes -s %{buildroot}%{_datadir}/%{capname}/Media/Tools
%fdupes -s %{buildroot}%{_datadir}/%{capname}/Media/Demos %{buildroot}%{_datadir}/%{capname}/Media/AdvancedDemos
%fdupes -s %{buildroot}%{_datadir}/%{capname}/Media/Common %{buildroot}%{_datadir}/%{capname}/Media/MyGUI_Media

%ldconfig_scriptlets -n libMyGUIEngine%{_sover}

%files
%doc README.md
%license COPYING.MIT
%dir %{_libexecdir}/%{name}
%{_libexecdir}/%{name}/plugins.cfg
%{_libexecdir}/%{name}/resources.xml
%{_datadir}/%{capname}/
%exclude %{_datadir}/%{capname}/Media/AdvancedDemos/
%exclude %{_datadir}/%{capname}/Media/Demos/
%exclude %{_datadir}/%{capname}/Media/Tools/

%files devel
%{_includedir}/%{capname}/
%{_libdir}/libMyGUIEngine.so
%{_libdir}/libMyGUI.OgrePlatform.a
%{_libdir}/pkgconfig/*.pc
%{_libdir}/cmake/MyGUI/

%files devel-doc
%doc Docs/html/*

%files -n libMyGUIEngine%{_sover}
%{_libdir}/libMyGUIEngine.so.*

%files demo
%{_bindir}/%{name}-Demo_*
%{_libexecdir}/%{name}/Demo_*
%{_datadir}/%{capname}/Media/AdvancedDemos/
%{_datadir}/%{capname}/Media/Demos/

%files tools
%{_bindir}/%{name}.sh
%{_bindir}/FontConverter
%{_bindir}/FontEditor
%{_bindir}/ImageEditor
%{_bindir}/LayoutEditor
%{_bindir}/SkinEditor
%{_libexecdir}/%{name}/FontConverter
%{_libexecdir}/%{name}/FontEditor
%{_libexecdir}/%{name}/ImageEditor
%{_libexecdir}/%{name}/LayoutEditor
%{_libexecdir}/%{name}/SkinEditor
# The tools' private EditorFramework helper builds shared with an unversioned
# SONAME upstream, so it ships in the tools package (see %%files tools).
%{_libdir}/libEditorFramework.so*
%{_datadir}/%{capname}/Media/Tools/
%{_datadir}/applications/FontEditor.desktop
%{_datadir}/applications/ImageEditor.desktop
%{_datadir}/applications/LayoutEditor.desktop
%{_datadir}/applications/SkinEditor.desktop
%{_datadir}/pixmaps/*.png

%changelog
