#
# spec file for package gimagereader
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for this file, and modifications and additions to the
# file, is the same license as for the pristine package itself (unless the
# license for the pristine package is not an Open Source License, in which
# case the license is the MIT License). An "Open Source License" is a license
# that conforms to the Open Source Definition (Version 1.9) published by the
# Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#

Name:           gimagereader
Version:        3.4.5
Release:        0
Summary:        A front-end to tesseract-ocr
License:        GPL-3.0-or-later
URL:            https://github.com/manisandro/gimagereader
Source0:        https://github.com/manisandro/gimagereader/releases/download/v%{version}/%{name}-%{version}.tar.xz
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  gettext-tools
BuildRequires:  intltool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  python3-gobject
BuildRequires:  pkgconfig(Qt6Concurrent)
BuildRequires:  pkgconfig(Qt6DBus)
BuildRequires:  pkgconfig(Qt6Network)
BuildRequires:  pkgconfig(Qt6PrintSupport)
BuildRequires:  pkgconfig(Qt6Widgets)
BuildRequires:  pkgconfig(Qt6Xml)
BuildRequires:  pkgconfig(QtSpell-qt6) >= 0.8.0
BuildRequires:  pkgconfig(cairomm-1.0)
BuildRequires:  pkgconfig(ddjvuapi)
BuildRequires:  pkgconfig(enchant-2)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(gtkmm-3.0)
BuildRequires:  pkgconfig(gtksourceview-4)
BuildRequires:  pkgconfig(gtkspellmm-3.0) >= 3.0.5
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(libxml++-5.0)
BuildRequires:  pkgconfig(libzip)
BuildRequires:  pkgconfig(pangomm-1.4)
BuildRequires:  pkgconfig(poppler-glib)
BuildRequires:  pkgconfig(poppler-qt6)
BuildRequires:  pkgconfig(quazip1-qt6)
BuildRequires:  pkgconfig(sane-backends)
BuildRequires:  pkgconfig(tesseract)
# Factory ships both PoDoFo 0.10 and 1.x, so name the branch explicitly to avoid an ambiguous provider
%if 0%{?suse_version} < 1699
BuildRequires:  pkgconfig(libpodofo) >= 0.10
%else
BuildRequires:  pkgconfig(libpodofo) >= 1.0
%endif

%description
gImageReader is a simple front-end to tesseract, with automatic page layout
detection, manually adjustable recognition regions, import from images,
scanning devices, the clipboard and screenshots, support for multipage PDF
documents, hOCR export, and built-in spellchecking.

%package common
Summary:        Common files for gImageReader
BuildArch:      noarch

%description common
gImageReader is a simple front-end to tesseract, with automatic page layout
detection, manually adjustable recognition regions, import from images,
scanning devices, the clipboard and screenshots, support for multipage PDF
documents, hOCR export, and built-in spellchecking.

This package contains the files common to the front-ends.

%package gtk
Summary:        GTK front-end to tesseract-ocr
Requires:       %{name}-common = %{version}-%{release}
Recommends:     tesseract-ocr-traineddata-eng

%description gtk
gImageReader is a simple front-end to tesseract, with automatic page layout
detection, manually adjustable recognition regions, import from images,
scanning devices, the clipboard and screenshots, support for multipage PDF
documents, hOCR export, and built-in spellchecking.

This package contains the GTK front-end.

%package qt6
Summary:        Qt6 front-end to tesseract-ocr
Requires:       %{name}-common = %{version}-%{release}
Recommends:     tesseract-ocr-traineddata-eng

%description qt6
gImageReader is a simple front-end to tesseract, with automatic page layout
detection, manually adjustable recognition regions, import from images,
scanning devices, the clipboard and screenshots, support for multipage PDF
documents, hOCR export, and built-in spellchecking.

This package contains the Qt6 front-end.

%prep
%autosetup

%build
# %%cmake always configures ./build, so the GTK front-end is built in a copy of the tree.
%cmake \
  -DENABLE_VERSIONCHECK=0 \
  -DGSETTINGS_COMPILE=OFF \
  -DINTERFACE_TYPE=qt6 \
  -DMANUAL_DIR="%{_docdir}/%{name}-common"
%cmake_build

cd ../..
cp -a %{name}-%{version} %{name}-%{version}-gtk
rm -rf %{name}-%{version}-gtk/build
cd %{name}-%{version}-gtk
%cmake \
  -DENABLE_VERSIONCHECK=0 \
  -DGSETTINGS_COMPILE=OFF \
  -DINTERFACE_TYPE=gtk \
  -DMANUAL_DIR="%{_docdir}/%{name}-common"
%cmake_build

%install
%cmake_install
%make_install -C ../%{name}-%{version}-gtk/build

%find_lang %{name}

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/gimagereader-gtk.desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/gimagereader-qt6.desktop

%files common -f %{name}.lang
%license COPYING
%doc AUTHORS NEWS README.md
%dir %{_datadir}/metainfo
%{_datadir}/icons/hicolor/48x48/apps/%{name}.png
%{_datadir}/icons/hicolor/128x128/apps/%{name}.png
%{_datadir}/icons/hicolor/256x256/apps/%{name}.png
%doc %{_docdir}/%{name}-common/

%files gtk
%{_bindir}/gimagereader-gtk
%{_datadir}/applications/gimagereader-gtk.desktop
%{_datadir}/metainfo/gimagereader-gtk.appdata.xml
%{_datadir}/glib-2.0/schemas/org.gnome.gimagereader.gschema.xml

%files qt6
%{_bindir}/gimagereader-qt6
%{_datadir}/applications/gimagereader-qt6.desktop
%{_datadir}/metainfo/gimagereader-qt6.appdata.xml

%changelog
