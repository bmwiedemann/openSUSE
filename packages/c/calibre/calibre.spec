#
# spec file for package calibre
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


%define my_qtversion 6.5.3
%define my_pyver 3.14
%global pythons python314

%{?sle15_python_module_pythons}

Name:           calibre
Version:        9.21.0
Release:        0
Summary:        EBook Management Application
License:        GPL-3.0-only
Group:          Productivity/Other
URL:            https://calibre-ebook.com
#Source0:        https://download.calibre-ebook.com/%%{version}/calibre-%%{version}.tar.xz
#Source1:        httpsy://calibre-ebook.com/signatures/calibre-%%{version}.tar.xz.sig
Source0:        https://github.com/kovidgoyal/calibre/releases/download/v%{version}/%{name}-%{version}.tar.xz
Source2:        https://calibre-ebook.com/signatures/kovid.gpg#/%{name}.keyring
Source5:        https://github.com/mathjax/MathJax/archive/3.1.4/mathjax-3.1.4.tar.gz
#Source6-URL:        https://github.com/LibreOffice/dictionaries/archive/master/hyphenation-dictionaries.tar.gz
# Must be comment out because obs/osc can not download it altought it is valid, and obs rise up an error when it enable.
# Source6 is backup if upstream change something again.
Source6:        hyphenation-dictionaries.tar.gz
# Source7-URL: https://salsa.debian.org/iso-codes-team/iso-codes/-/archive/main/iso-codes-main.zip
# Must be comment out because obs/osc can not download it altought it is valid, and obs rise up an error when it enable.
# Source7 is backup if upstream change something again.
Source7:        iso-codes-main.zip
# Missing user-agent-data.json since 6.12.0.
# Fix: FileNotFoundError: [Errno 2] No such file or directory: '/usr/share/calibre/user-agent-data.json'
# Use from inside https://github.com/kovidgoyal/calibre/releases/download/v6.14.0/calibre-6.14.0-x86_64.txz
Source8:        user-agent-data.json
Source100:      %{name}-rpmlintrc
# PATCH-FIX-OPENSUSE: install locale files the openSUSE way
Patch2:         %{name}-setup.install.py.diff
# PATCH-FIX-OPENSUSE: disabling Autoupdate Searcher
Patch3:         %{name}-no-update.diff
ExclusiveArch:  aarch64 x86_64 riscv64
BuildRequires:  cmake >= 3.27.6
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  help2man
BuildRequires:  hicolor-icon-theme
BuildRequires:  update-desktop-files

# A note on BuildRequires and Requires:
#
# Requires should always be a subset of BuildRequires. If there are packages
# that are only Required
# * there is no way to check whether these packages are available in the given
#   repositories unless you install the package (the build environment only
#   contains packages from the given repositories and the project
# * the project's repository might become inconsistent, because Required
#   packages do not block a build. So a package might get published, although
#   a Required package does not build
# For those reasons put Requires also in the BuildRequires list below
BuildRequires:  chmlib-devel >= 0.40
#BuildRequires:  dbus-1-python3 >= 1.2.0
BuildRequires:  chmlib-devel >= 0.40
# upstream use: freetype2-devel >= 2.14.1
BuildRequires:  freetype2-devel >= 2.13.2
BuildRequires:  graphite2-devel >= 1.3.14
BuildRequires:  hyphen-devel >= 2.8.8
#upstream use:  iconv >= 1.18
BuildRequires:  liberation-fonts
BuildRequires:  libjpeg8-devel
BuildRequires:  libmtp-devel >= 1.1.22
# upstream use: libopenssl-3-devel >= 3.5.7
BuildRequires:  libopenssl-3-devel >= 3.5.3
BuildRequires:  libpoppler-devel >= 25.11.0
BuildRequires:  libstemmer-devel >= 3.0.1
BuildRequires:  libwmf-devel >= 0.2.8
# upstream use libpodofo >= 1.1.2
BuildRequires:  pkgconfig(libpodofo) >= 1.1.1
# upstream use: mozjpeg >= 4.1.5
BuildRequires:  nodejs >= 22
BuildRequires:  %{pythons}
BuildRequires:  optipng >= 0.9.1
BuildRequires:  poppler-tools >= 25.11.0
BuildRequires:  python-rpm-macros
BuildRequires:  qt6-core-private-devel >= %{my_qtversion}
BuildRequires:  qt6-declarative-devel >= %{my_qtversion}
BuildRequires:  qt6-gui-private-devel >= %{my_qtversion}
BuildRequires:  qt6-imageformats-devel >= %{my_qtversion}
BuildRequires:  qt6-platformsupport-private-devel >= %{my_qtversion}
BuildRequires:  qt6-wayland-devel >= %{my_qtversion}
BuildRequires:  pkgconfig(ffnvcodec) >= 11.1
#BuildRequires:  python311-dbus-python
BuildRequires:  xdg-utils >= 1.0.2
BuildRequires:  pkgconfig(Qt6Core) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Gui) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Multimedia) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Network) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Positioning) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Sensors) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6ShaderTools) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Svg) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6WebChannel) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6WebEngineCore) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6WebEngineWidgets) >= %{my_qtversion}
BuildRequires:  pkgconfig(Qt6Widgets) >= %{my_qtversion}
BuildRequires:  pkgconfig(dbus-glib-1) >= 0.114
BuildRequires:  pkgconfig(espeak-ng)
BuildRequires:  pkgconfig(fontconfig) >= 2.17.1
BuildRequires:  pkgconfig(glib-2.0) >= 2.88.1
# upstream use: pkgconfig(gpg-error) >= 1.56
BuildRequires:  pkgconfig(gpg-error) >= 1.51
BuildRequires:  pkgconfig(hunspell) >= 1.7.2
BuildRequires:  pkgconfig(icu-i18n) >= 78.1
BuildRequires:  pkgconfig(libavcodec)
BuildRequires:  pkgconfig(libavdevice)
BuildRequires:  pkgconfig(libavfilter)
BuildRequires:  pkgconfig(libavformat)
BuildRequires:  pkgconfig(libavutil)
###BuildRequires:  pkgconfig(libpostproc)
BuildRequires:  pkgconfig(libswscale)
#
BuildRequires:  pkgconfig(libffi) >= 3.5.2
BuildRequires:  libjbig-devel >= 2.1
BuildRequires:  pkgconfig(libgcrypt) >= 1.11.3
###BuildRequires:  pkgconfig(libjpeg) >= 3.2.1
BuildRequires:  pkgconfig(libmspack)
# upstream use: pkgconfig(libopenjp2) >= 2.5.4
BuildRequires:  pkgconfig(libopenjp2) >= 2.5.2
# upstream use: pkgconfig(libpng16) >= 1.6.57
BuildRequires:  pkgconfig(libpng16) >= 1.6.44
BuildRequires:  pkgconfig(libavif) >= 1.0.4
BuildRequires:  pkgconfig(libonnxruntime) >= 1.30.0
# upstream use: pkgconfig(libopenjp2) >= 2.5.4
BuildRequires:  pkgconfig(libopenjp2) >= 2.5.2
BuildRequires:  pkgconfig(libtiff-4) >= 4.7.1
BuildRequires:  pkgconfig(libusb-1.0) >= 1.0.30
BuildRequires:  pkgconfig(libwebp) >= 1.6.0
BuildRequires:  pkgconfig(ncurses) >= 6.5
BuildRequires:  pkgconfig(readline) >= 8.3
BuildRequires:  pkgconfig(sqlite3) >= 3.53.2
BuildRequires:  pkgconfig(uchardet) >= 0.0.8
# calibre no longer depends on ImageMagick
# but keept BuildRequires to convert icon to serveral sizes
BuildRequires:  pkgconfig(ImageMagick) >= 6.5.9
BuildRequires:  %{python_module Brotli >= 1.2.0}
BuildRequires:  %{python_module Deprecated >= 1.3.1}
BuildRequires:  %{python_module FontTools >= 4.61.0}
BuildRequires:  jxrlib-devel >= 0.2.4
# upstrem use:  libjpeg-turbo >= 3.2.1
BuildRequires:  libjpeg-turbo >= 3.0.4
BuildRequires:  pkgconfig(lcms2) >= 2.17
BuildRequires:  pkgconfig(libjxl) >= 0.12.0
BuildRequires:  pkgconfig(libxml-2.0) >= 2.15.3
BuildRequires:  pkgconfig(libxslt) >= 1.1.45
BuildRequires:  pkgconfig(lua)
# Not in suse BuildRequires:  %%{python_module MacFSEvents >= 0.8.4}
BuildRequires:  %{python_module Markdown >= 3.10.0}
BuildRequires:  %{python_module Pillow >= 12.1.1}
BuildRequires:  %{python_module PyQt6 >= 6.10.1}
BuildRequires:  %{python_module PyQt6-WebEngine >= 6.10.1}
BuildRequires:  %{python_module PyQt6-sip >= 13.10.2}
BuildRequires:  %{python_module Pygments >= 2.20.0}
BuildRequires:  %{python_module apsw >= 3.51.1.0}
BuildRequires:  %{python_module base >= %{my_pyver}}
BuildRequires:  %{python_module beautifulsoup4 >= 4.14.3}
BuildRequires:  %{python_module chardet >= 5.2.0}
BuildRequires:  %{python_module css-parser >= 1.0.10}
BuildRequires:  %{python_module dateutil >= 2.9.0}
BuildRequires:  %{python_module devel >= %{my_pyver}}
BuildRequires:  %{python_module dnspython >= 2.8.0}
BuildRequires:  %{python_module feedparser >= 6.0.12}
BuildRequires:  %{python_module feedparser-sgmllib >= 2.0.1}
BuildRequires:  %{python_module html2text >= 2025.4.15}
BuildRequires:  %{python_module html5-parser >= 0.4.12}
BuildRequires:  %{python_module html5lib >= 1.1}
BuildRequires:  %{python_module ifaddr >= 0.2.0}
BuildRequires:  %{python_module inflate64 >= 1.0.4}
BuildRequires:  %{python_module jaconv >= 0.4.1}
BuildRequires:  %{python_module jeepney >= 0.9.0}
BuildRequires:  %{python_module kgcss >= 1.4.1}
BuildRequires:  %{python_module kovidgoyal-langtool >= 1.3.0}
BuildRequires:  %{python_module kovidgoyal-langtool-devel >= 1.3.0}
BuildRequires:  %{python_module lxml >= 6.0.2}
BuildRequires:  %{python_module lxml_html_clean >= 0.4.4}
BuildRequires:  %{python_module mechanize >= 0.4.10}
BuildRequires:  %{python_module msgpack >= 1.1.2}
BuildRequires:  %{python_module multivolumefile >= 0.2.3}
BuildRequires:  %{python_module netifaces >= 0.11.0}
BuildRequires:  %{python_module psutil >= 7.1.3}
# upstream use py7zr >= 1.1.2
BuildRequires:  %{python_module py7zr >= 1.1.0}
BuildRequires:  %{python_module pybcj >= 1.0.7}
BuildRequires:  %{python_module pychm >= 0.8.6}
BuildRequires:  %{python_module pycryptodome >= 3.23.0}
# Not in suse BuildRequires:  %%{python_module pykakasi >= 2.3.0}
BuildRequires:  %{python_module pyppmd >= 1.3.1}
BuildRequires:  %{python_module pystache >= 0.6.8}
BuildRequires:  %{python_module regex >= 2025.11.3}
BuildRequires:  %{python_module sgmllib3k >= 1.0.0}
BuildRequires:  %{python_module soupsieve >= 2.8}
BuildRequires:  %{python_module texttable >= 1.7.0}
# Not in suse BuildRequires:  %%{python_module unrardll >= 0.1.7}
BuildRequires:  %{python_module webencodings >= 0.5.1}
BuildRequires:  %{python_module wrapt >= 2.0.1}
BuildRequires:  %{python_module xxhash >= 3.6.0}
# upstream use zeroconf >= 0.148.0
BuildRequires:  %{python_module zeroconf >= 0.136.0}
BuildRequires:  %{python_module qt6-devel >= %{my_qtversion}}
BuildRequires:  %{python_module qtwebengine-qt6 >= %{my_qtversion}}
BuildRequires:  %{python_module six >= 1.17.0}
BuildRequires:  %{python_module typing-extensions >= 4.15.0}
BuildRequires:  %{python_module tzdata >= 2025.2}
BuildRequires:  %{python_module tzlocal >= 5.3.1}
# [build-system]
BuildRequires:  %{python_module installer >= 0.7.0}
BuildRequires:  %{python_module build >= 1.3.0}
BuildRequires:  %{python_module packaging >= 21.3}
BuildRequires:  %{python_module ply >= 3.11}
BuildRequires:  %{python_module poetry-core >= 2.2.1}
BuildRequires:  %{python_module pybind11 >= 3.0.1}
BuildRequires:  %{python_module pyproject-hooks >= 1.2.0}
BuildRequires:  %{python_module setuptools >= 80.9.0}
BuildRequires:  %{python_module setuptools_scm >= 9.2.2}
BuildRequires:  %{python_module sip-devel >= 6.14.0}
BuildRequires:  %{python_module wheel >= 0.46.2}
# upstream use pyqt-builder >= 1.19.1
BuildRequires:  %{python_module pyqt-builder >= 1.19.0}
BuildRequires:  %{python_module pywebpush}
# missing in suse: BuildRequires:  %%{python_module speechd >= 0.12.1}

Requires(pretrans): findutils
Requires:       %{python_flavor}-Brotli >= 1.2.0
Requires:       %{python_flavor}-Deprecated >= 1.3.1
Requires:       %{python_flavor}-FontTools >= 4.61.0
Requires:       bzip2 >= 1.0.8
Requires:       chmlib >= 0.40
Requires:       expat >= 2.7.3
Requires:       liberation-fonts
Requires:       libjpeg-turbo >= 3.0.4
Requires:       libmtp9 >= 1.1.22
Requires:       libpng16-16 >= 1.6.44
Requires:       libsqlite3-0 >= 3.53.2
Requires:       libwmf >= 0.2.8
Requires:       optipng >= 0.9.1
Requires:       poppler-tools >= 23.08.0
Requires:       sqlite3 >= 3.43.0
Requires:       unrar >= 7.2.2
Requires:       xdg-utils >= 1.0.2
Requires:       xz >= 5.8.3
# upstream use zlib >= 1.3.2
Requires:       zlib >= 1.3.1
Requires:       zstd >= 1.5.7
# Not in suse Requires: %%{python_flavor}-MacFSEvents >= 0.8.4
Requires:       %{python_flavor}-Markdown >= 3.10.0
Requires:       %{python_flavor}-Pillow >= 12.1.1
Requires:       %{python_flavor}-PyQt6 >= 6.10.1
Requires:       %{python_flavor}-PyQt6-WebEngine >= 6.10.1
Requires:       %{python_flavor}-PyQt6-sip >= 13.10.2
Requires:       %{python_flavor}-Pygments >= 2.20.0
Requires:       %{python_flavor}-apsw >= 3.51.1.0
Requires:       %{python_flavor}-base >= %{my_pyver}
Requires:       %{python_flavor}-beautifulsoup4 >= 4.14.3
Requires:       %{python_flavor}-chardet >= 5.2.0
Requires:       %{python_flavor}-css-parser >= 1.0.10
Requires:       %{python_flavor}-dateutil >= 2.9.0
Requires:       %{python_flavor}-dnspython >= 2.8.0
Requires:       %{python_flavor}-feedparser >= 6.0.12
Requires:       %{python_flavor}-feedparser-sgmllib >= 2.0.2
Requires:       %{python_flavor}-html2text >= 2025.4.15
Requires:       %{python_flavor}-html5-parser >= 0.4.12
Requires:       %{python_flavor}-html5lib >= 1.1
Requires:       %{python_flavor}-ifaddr >= 0.2.0
Requires:       %{python_flavor}-inflate64 >= 1.0.4
Requires:       %{python_flavor}-jaconv >= 0.4.1
Requires:       %{python_flavor}-jeepney >= 0.9.0
Requires:       %{python_flavor}-kgcss >= 1.4.1
Requires:       %{python_flavor}-kovidgoyal-langtool >= 1.3.0
Requires:       %{python_flavor}-lxml >= 6.0.2
Requires:       %{python_flavor}-lxml_html_clean >= 0.4.4
Requires:       %{python_flavor}-mechanize >= 0.4.10
Requires:       %{python_flavor}-msgpack >= 1.1.2
Requires:       %{python_flavor}-multivolumefile >= 0.2.3
Requires:       %{python_flavor}-netifaces >= 0.11.0
Requires:       %{python_flavor}-psutil >= 7.1.3
# upstream use py7zr >= 1.1.2
Requires:       %{python_flavor}-py7zr >= 1.1.0
Requires:       %{python_flavor}-pybcj >= 1.0.7
Requires:       %{python_flavor}-pychm >= 0.8.6
Requires:       %{python_flavor}-pycryptodome >= 3.23.0
# Not in suse Requires: %%{python_flavor}-pykakasi >= 2.3.0
Requires:       %{python_flavor}-pyppmd >= 1.3.1
Requires:       %{python_flavor}-pystache >= 0.6.8
Requires:       %{python_flavor}-regex >= 2025.11.3
Requires:       %{python_flavor}-sgmllib3k >= 1.0.0
Requires:       %{python_flavor}-soupsieve >= 2.8
Requires:       %{python_flavor}-texttable >= 1.7.0
# Not in suse Requires: %%{python_flavor}-unrardll >= 0.1.7
Requires:       %{python_flavor}-webencodings >= 0.5.1
Requires:       %{python_flavor}-wrapt >= 2.0.1
Requires:       %{python_flavor}-xxhash >= 3.6.0
# upstream use zeroconf >= 0.148.0
Requires:       %{python_flavor}-zeroconf >= 0.136.0
Requires:       %{python_flavor}-qt6 >= %{my_qtversion}
Requires:       %{python_flavor}-qtwebengine-qt6 >= %{my_qtversion}
Requires:       %{python_flavor}-six >= 1.17.0
Requires:       %{python_flavor}-typing-extensions >= 4.15.0
Requires:       %{python_flavor}-tzdata >= 2025.2
Requires:       %{python_flavor}-tzlocal >= 5.3.1

BuildRoot:      %{_tmppath}/%{name}-%{version}-build

%description
Calibre is an ebook library manager. It can view, convert and catalog
ebooks in most of the major ebook formats. It can also talk to a few
ebook reader devices. It can go out on the Internet and fetch
metadata for books. It can download newspapers and convert them
into ebooks for convenient reading.

%prep
%setup -q -a5 -a6
%patch -P 2 -p1
%patch -P 3 -p1 -b .no-update

# dos2unix newline conversion
sed -i 's/\r//' src/calibre/web/feeds/recipes/*

# remove shebangs
sed -i -e '/^#!\//, 1d' src/calibre/*/*/*/*/*.py
sed -i -e '/^#!\//, 1d' src/calibre/*/*/*/*.py
sed -i -e '/^#!\//, 1d' src/calibre/*/*/*.py
sed -i -e '/^#![ ]*\//, 1d' src/calibre/*/*.py
sed -i -e '/^#!\//, 1d' src/calibre/*.py
sed -i -e '/^#!\//, 1d' resources/default_tweaks.py

# remove the executable flag from files
find src/calibre -name "*.py" -type f -exec chmod -x {} +
chmod -x recipes/*.recipe

# rpmlint: wrong-script-interpreter /usr/bin/env python3
##find setup -type f  | xargs sed -i -e 's|#!/usr/bin/env python|#!/usr/bin/python3|g'

# use system mspack (mga#15218)
##rm -f src/calibre/utils/lzx/mspack.h
##sed -i 's| calibre/utils/lzx/mspack.h||' setup/extensions.json

%build
export \
LANG="en_US.UTF8" \
CFLAGS="%{optflags}" \
CXXFLAGS="%{optflags}"

###python setup.py build
CALIBRE_PY3_PORT=1 python%my_pyver setup.py build

#python%%python_bin_suffix setup.py iso639
#python%%python_bin_suffix setup.py iso3166
#python%%python_bin_suffix setup.py translations
CALIBRE_PY3_PORT=1 python%my_pyver setup.py gui

#%%{__python3} setup.py resources \
#	--path-to-liberation_fonts %%{_datadir}/fonts/truetype \
#	--system-liberation_fonts \
#	--path-to-hyphenation `pwd`/dictionaries-master \
#	--path-to-mathjax `pwd`/MathJax-3.1.4
#%%{__python%%python_bin_suffix} setup.py man_pages

%install
###python setup.py install \
CALIBRE_PY3_PORT=1 python%my_pyver setup.py install \
   --prefix=%{_prefix} \
   --root=%{buildroot}%{_prefix} \
   --staging-bindir=%{buildroot}%{_bindir} \
   --staging-libdir=%{buildroot}%{_libdir} \
   --staging-sharedir=%{buildroot}%{_datadir} \
   --staging-mandir=%{buildroot}%{_mandir} \
   --libdir=%{_libdir}

# GENERATE AND INSTALL HIRES ICONS INTO HICOLOR DIR (PRESENT ICON LOOKS BLURRED ON HiDPI)
for i in 24 32 48 64 128 256 512
do
  mkdir -p %{buildroot}%{_datadir}/icons/hicolor/${i}x${i}/apps
  convert -strip icons/calibre.png \
          -resize ${i}x${i} %{buildroot}%{_datadir}/icons/hicolor/${i}x${i}/apps/%{name}.png
done

%suse_update_desktop_file -i -n -N "Calibre E-Book Management" -G "Calibre E-Book library management" calibre-gui
%suse_update_desktop_file -i -n -N "Calibre E-Book Editor" -G "Calibre Editor for E-Books" calibre-ebook-edit
%suse_update_desktop_file -i -n -N "Calibre E-Book Viewer" -G "Calibre Viewer for E-Books" calibre-ebook-viewer
%suse_update_desktop_file -i -n -N "Calibre LRF Viewer" -G "Calibre Viewer for LRF files" calibre-lrfviewer

# rpmlint: wrong-script-interpreter /usr/bin/env python3
find %{buildroot}%{_bindir} -type f  | xargs sed -i -e 's:#!/usr/bin/env python3:#!/usr/bin/python%my_pyver:g'
find %{buildroot}%{_libdir}/calibre -type f  | xargs sed -i -e 's:#!/usr/bin/env python3:#!/usr/bin/python%my_pyver:g'

# these are provided as separate packages
rm -r %{buildroot}%{_libdir}/%{name}/odf

# Also the Liberation fonts are provided as separate
# packages, but a symbolic link to each is needed.
for font in %{buildroot}%{_datadir}/%{name}/fonts/liberation/*.ttf
do
    rm ${font}
    ln -s %{_datadir}/fonts/truetype/$(basename ${font}) %{buildroot}%{_datadir}/%{name}/fonts/liberation/
done

# Fix missing user-agent-data.json
# With version 6.15.0 it is available again. So we use it again from source but let the code in.
#install -Dm 0644 %%{SOURCE8} %%{buildroot}%%{_datadir}/%%{name}/user-agent-data.json

%fdupes %{buildroot}%{_prefix}

# bsc#1022710, bsc#1104597: fix upgrade
# liberation had become a symlink in Leap and RPM does not like to overwrite a directory with a symlink (or vice versa).
# Later, liberation became a directory again.
# This scriptlet supports both upgrade scenarios.  Sort of.
# When converting from a link into a directory, it will complain about conflicting files with liberation-fonts.

%pretrans -p <lua>
path = "%{_datadir}/%{name}/fonts/liberation"
st = posix.stat(path)
if st and st.type == "link" then
   os.remove(path)
end
-- This depends on the assumption that the directory should only contain symbolic links.
if st and st.type == "directory" then
  os.execute("find " .. path .. " -type f -delete")
end

%check
# don't know why Leap rise up an error. Does anyone know the reason?
%if 0%{?suse_version} > 1500
TEST_EXCLUDE=(
    --exclude-test-name unrar                       # is not in openSUSE oss
    --exclude-test-name zeroconf                    # rise up build error
%if 0%{?suse_version} >= 1600
    --exclude-test-name test_piper                   # rise up build error
    --exclude-test-name test_plugins                 # rise up build error since disable_piper.patch
    --exclude-test-name test_pykakasi                # rise up build errror because of pykakasi
    --exclude-test-name test_import_of_all_python_modules # rise up build error because of pykakasi and piper
    --exclude-test-name test_qt                      # rise up build errror because of cwebp
    --exclude-test-name test_speech_dispatcher       # rise up build error because of python-speechd
    --exclude-test-name test_langtool                # calibre want static linked

%endif
%if 0%{?qemu_user_space_build}
    --exclude-test-name test_recipe_browser_webengine # sandbox not supported
%endif
)

CALIBRE_PY3_PORT=1 SKIP_QT_BUILD_TEST=1 python%my_pyver setup.py test "${TEST_EXCLUDE[@]}"
%endif

%if 0%{?suse_version} <= 1320
%post
%desktop_database_post
%icon_theme_cache_post

%postun
%desktop_database_postun
%icon_theme_cache_postun
%endif

%files
# -f %%{name}.lang  -f iso639.lang
%license COPYRIGHT LICENSE LICENSE.rtf
%{_bindir}/*
%{_datadir}/applications/%{name}-gui.desktop
%{_datadir}/applications/%{name}-ebook-edit.desktop
%{_datadir}/applications/%{name}-ebook-viewer.desktop
%{_datadir}/applications/%{name}-lrfviewer.desktop
%dir %{_datadir}/icons/hicolor/512x512
%dir %{_datadir}/icons/hicolor/512x512/apps
%{_datadir}/icons/hicolor/*/apps/*.png
%{_datadir}/icons/hicolor/*/mimetypes/*.png
%{_datadir}/mime/packages/calibre-mimetypes.xml
%{_datadir}/%{name}/
%{_datadir}/%{name}/user-agent-data.json
%{_libdir}/%{name}/
%dir %{_datadir}/metainfo
%{_datadir}/metainfo/%{name}-gui.metainfo.xml
%{_datadir}/metainfo/%{name}-ebook-edit.metainfo.xml
%{_datadir}/metainfo/%{name}-ebook-viewer.metainfo.xml
%{_datadir}/bash-completion/completions/%{name}*
%{_datadir}/bash-completion/completions/*ebook*
%{_datadir}/bash-completion/completions/lrf*
%{python_sitearch}/init_calibre.py

%changelog
