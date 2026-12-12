#
# spec file for package gtkspellmm3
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

Name:           gtkspellmm3
Version:        3.0.5
Release:        0
Summary:        C++ bindings for GtkSpell
License:        GPL-2.0-or-later
URL:            https://github.com/manisandro/gtkspellmm
Source0:        https://downloads.sourceforge.net/project/gtkspell/gtkspellmm/gtkspellmm-%{version}.tar.xz
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(atkmm-1.6)
BuildRequires:  pkgconfig(glibmm-2.4)
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(gtkmm-3.0)
BuildRequires:  pkgconfig(gtkspell3-3.0)
BuildRequires:  pkgconfig(pangomm-1.4)

%description
GtkSpell provides word-processor-style highlighting and replacement of
misspelled words in a GtkTextView widget as you type. Right-clicking a
misspelled word pops up a menu of suggested replacements.

This package contains the C++ bindings for GtkSpell 3.

%package -n libgtkspellmm-3_0-0
Summary:        C++ bindings for GtkSpell

%description -n libgtkspellmm-3_0-0
GtkSpell provides word-processor-style highlighting and replacement of
misspelled words in a GtkTextView widget as you type. Right-clicking a
misspelled word pops up a menu of suggested replacements.

This package contains the shared library for the C++ bindings for GtkSpell 3.

%package devel
Summary:        Development files for gtkspellmm3
Requires:       libgtkspellmm-3_0-0 = %{version}-%{release}
Requires:       pkgconfig(gtkmm-3.0)
Requires:       pkgconfig(gtkspell3-3.0)

%description devel
GtkSpell provides word-processor-style highlighting and replacement of
misspelled words in a GtkTextView widget as you type. Right-clicking a
misspelled word pops up a menu of suggested replacements.

This package contains the development files for the C++ bindings for
GtkSpell 3.

%post -n libgtkspellmm-3_0-0 -p /sbin/ldconfig
%postun -n libgtkspellmm-3_0-0 -p /sbin/ldconfig

%prep
%autosetup -n gtkspellmm-%{version}

%build
%configure --disable-documentation --disable-static
%make_build

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print

%files -n libgtkspellmm-3_0-0
%license COPYING
%doc AUTHORS NEWS README
%{_libdir}/libgtkspellmm-3.0.so.0
%{_libdir}/libgtkspellmm-3.0.so.0.2.0

%files devel
%{_includedir}/gtkspellmm-3.0/
%{_libdir}/gtkspellmm-3.0/
%{_libdir}/libgtkspellmm-3.0.so
%{_libdir}/pkgconfig/gtkspellmm-3.0.pc

%changelog
