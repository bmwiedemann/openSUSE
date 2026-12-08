#
# spec file for package geeqie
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


Name:           geeqie
Version:        3.5
Release:        0
Summary:        Lightweight Gtk+ based image viewer
License:        GPL-2.0-or-later
Group:          Productivity/Graphics/Viewers
URL:            https://www.geeqie.org
Source0:        https://github.com/BestImageViewer/%{name}/releases/download/v%{version}/%{name}-%{version}.tar.xz
Source1:        https://github.com/BestImageViewer/%{name}/releases/download/v%{version}/%{name}-%{version}.tar.xz.asc
Source2:        geeqie.keyring
BuildRequires:  c++_compiler
BuildRequires:  docbook_4
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  graphviz
BuildRequires:  libjpeg-devel
BuildRequires:  libtiff-devel
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  python3-lxml
BuildRequires:  vim
BuildRequires:  yelp-tools
BuildRequires:  yelp-xsl
BuildRequires:  pkgconfig(OpenEXR) >= 3.0.0
BuildRequires:  pkgconfig(cfitsio)
BuildRequires:  pkgconfig(ddjvuapi) >= 2.5.27
BuildRequires:  pkgconfig(exiv2) >= 0.18
BuildRequires:  pkgconfig(glib-2.0) >= 2.66
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.66
BuildRequires:  pkgconfig(gtk4) >= 4.18
BuildRequires:  pkgconfig(libarchive) >= 3.4.0
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libffmpegthumbnailer) >= 2.1.0
BuildRequires:  pkgconfig(libheif) >= 1.3.2
BuildRequires:  pkgconfig(libjxl) >= 0.6.1
BuildRequires:  pkgconfig(libopenjp2) >= 2.3.0
BuildRequires:  pkgconfig(libraw) >= 0.20
BuildRequires:  pkgconfig(libspelling-1)
BuildRequires:  pkgconfig(libwebp) >= 0.6.1
BuildRequires:  pkgconfig(libwebpdemux) >= 0.6.1
BuildRequires:  pkgconfig(lua) >= 5.3
BuildRequires:  pkgconfig(pango) >= 1.46
BuildRequires:  pkgconfig(poppler-glib) >= 0.62
BuildRequires:  pkgconfig(shumate-1.0) >= 1.5.0

%description
Geeqie is a lightweight image viewer for Linux, BSDs and compatibles.

%lang_package

%prep
%autosetup -p1

%build
%meson \
  -Dgq_helpdir=%{_docdir}/%{name} \
  -Dgq_htmldir=%{_docdir}/%{name} \
  -Dhelp_pdf=disabled \
  %{nil}
%meson_build

%install
%meson_install
# duplicate doc noise for maintainers
rm -rf %{buildroot}%{_datadir}/doc/%{name}/
# users install an RPM
rm -f %{buildroot}%{_docdir}/geeqie/INSTALL.md
%find_lang %{name} %{?no_lang_C}
%fdupes %{buildroot}/%{_prefix}

# Already in the license directory
rm %{buildroot}%{_docdir}/%{name}/COPYING

%files
%license COPYING
%doc NEWS README.md
%{_bindir}/geeqie
%{_datadir}/applications/org.geeqie.{Geeqie,cache-maintenance}.desktop
%{_datadir}/bash-completion/completions/geeqie
%{_datadir}/icons/hicolor/scalable/apps/geeqie.svg
%{_datadir}/geeqie/
%{_datadir}/icons/hicolor/scalable/apps/org.geeqie.Geeqie.svg
%{_datadir}/metainfo/org.geeqie.Geeqie.metainfo.xml
%{_prefix}/lib/geeqie/
%{_mandir}/man1/geeqie.1%{?ext_man}
%{_defaultdocdir}/%{name}/

%files lang -f %{name}.lang

%changelog
