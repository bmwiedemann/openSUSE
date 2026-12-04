#
# spec file for package libgsf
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


Name:           libgsf
Version:        1.14.61
Release:        0
Summary:        I/O library for dealing with structured file formats
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
Group:          Development/Libraries/GNOME
URL:            https://www.gnome.org
Source:         https://download.gnome.org/sources/libgsf/1.14/%{name}-%{version}.tar.xz

BuildRequires:  intltool
BuildRequires:  libbz2-devel
BuildRequires:  perl(XML::Parser)
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(gio-2.0) >= 2.26.0
BuildRequires:  pkgconfig(glib-2.0) >= 2.26.0
BuildRequires:  pkgconfig(gobject-2.0) >= 2.26.0
BuildRequires:  pkgconfig(gobject-introspection-1.0) >= 1.0.0
BuildRequires:  pkgconfig(libxml-2.0) >= 2.4.16
BuildRequires:  unzip
BuildRequires:  valgrind
Requires:       libgsf-1-114

%description
The libgsf library is an extensible I/O abstraction library for dealing
with structured file formats.

%package tools
Summary:        Tools from libgsf, a structured file formats handling library
Group:          Productivity/Office/Other

%description tools
The libgsf library is an extensible I/O abstraction library for dealing
with structured file formats.

%package -n gsf-office-thumbnailer
Summary:        Office files thumbnailer for the GNOME desktop
Group:          Productivity/Office/Other

%description -n gsf-office-thumbnailer
This package provides a thumbnailer for office files.

%package 1-114
Summary:        I/O library for dealing with structured file formats
# To make lang package installable
Group:          System/Libraries
Provides:       %{name} = %{version}
# With libgsf 1.14.22 (first in 12.2), gnome-vfs and bonobo support got dropped, so no more gnome package.
Obsoletes:      libgsf-gnome < 1.14.22
# With libgsf 1.14.23 (first in 12.2), we prefer to use introspection
Obsoletes:      python-gsf < 1.14.23
#

%description 1-114
The libgsf library is an extensible I/O abstraction library for dealing
with structured file formats.

%package -n typelib-1_0-Gsf-1
Summary:        Introspection bindings for the GNOME desktop Office files thumbnailer
Group:          System/Libraries

%description -n typelib-1_0-Gsf-1
The libgsf library is an extensible I/O abstraction library for dealing
with structured file formats.

%package devel
Summary:        Development files for libgsf, a structured file format handling library
Group:          Development/Libraries/GNOME
Requires:       libgsf-1-114 = %{version}
Requires:       typelib-1_0-Gsf-1 = %{version}
Provides:       %{name}-doc = %{version}
Obsoletes:      %{name}-doc < %{version}
#

%description devel
The libgsf library is an extensible I/O abstraction library for dealing
with structured file formats.

%lang_package

%prep
%autosetup

%build
%configure --disable-static \
        --enable-introspection
%make_build

%install
%make_install
%find_lang %{name}
find %{buildroot} -type f -name "*.la" -delete -print

%check
# unzip provides unzip/zipinfo for the perl harness, perl(XML::Parser)
# is used by LibGsfTest.pm, and valgrind runs the four valgrind tests
# (t8000, t8020, t8040, t8050). All three are in BuildRequires.
%make_build check

%ldconfig_scriptlets 1-114

%files tools
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/gsf
%{_bindir}/gsf-vba-dump
%{_mandir}/man1/gsf.1%{ext_man}
%{_mandir}/man1/gsf-vba-dump.1%{ext_man}

%files -n gsf-office-thumbnailer
%{_bindir}/gsf-office-thumbnailer
%{_mandir}/man1/gsf-office-thumbnailer.1%{ext_man}
%dir %{_datadir}/thumbnailers
%{_datadir}/thumbnailers/gsf-office.thumbnailer

%files 1-114
%license COPYING
%doc AUTHORS ChangeLog NEWS README
%{_libdir}/libgsf-1.so.*

%files -n typelib-1_0-Gsf-1
%{_libdir}/girepository-1.0/Gsf-1.typelib

%files devel
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/libgsf-1
%{_datadir}/gir-1.0/Gsf-1.gir
%{_datadir}/gtk-doc/

%files lang -f %{name}.lang

%changelog
