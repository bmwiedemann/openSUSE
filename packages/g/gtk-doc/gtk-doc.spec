#
# spec file for package gtk-doc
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


%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "doc"
%bcond_without  doc
%define psuffix -manual
%else
%bcond_with     doc
%endif
%if "%{flavor}" == "test"
%bcond_without  test
%define psuffix -test
%else
%bcond_with     test
%endif

Name:           gtk-doc%{?psuffix}
Version:        1.37.1
Release:        0
%if !%{with doc} && !%{with test}
Summary:        GTK+ Documentation Generator
License:        GPL-2.0-or-later
Group:          Productivity/Publishing/SGML
%elif %{with doc}
Summary:        Manual for Gtkdoc
License:        GFDL-1.1-or-later
Group:          Documentation/HTML
%else
Summary:        Test suite for Gtkdoc
License:        GPL-2.0-or-later
Group:          Productivity/Publishing/SGML
%endif
URL:            http://www.gtk.org/gtk-doc/
Source0:        gtk-doc-%{version}.tar.xz

%if %{with doc} || %{with test}
BuildArch:      noarch
%endif

BuildRequires:  docbook-xsl-stylesheets
BuildRequires:  libxml2-tools
BuildRequires:  meson >= 0.62
BuildRequires:  pkgconfig
BuildRequires:  python3-base
BuildRequires:  python3-pygments
BuildRequires:  sgml-skel
BuildRequires:  xsltproc

%if %{with doc}
BuildRequires:  fdupes
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  yelp-tools
# gtk-doc-manual was split from the main package
Provides:       gtk-doc:%{_datadir}/help/C/gtk-doc-manual/index.docbook
Conflicts:      gtk-doc < %{version}-%{release}
Conflicts:      gtk-doc-lang < %{version}-%{release}
%elif %{with test}
BuildRequires:  gcc
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  python3-lxml
BuildRequires:  python3-parameterized
%else
Requires:       docbook-xsl-stylesheets
Requires:       docbook_4
Requires:       glib2-devel
Requires:       libxml2-tools
Requires:       python3-pygments
Requires:       xsltproc
Recommends:     gtk-doc-manual
# Old for <= 10.2 & CODE10
Provides:       gtkdoc = %{version}
Obsoletes:      gtkdoc < %{version}
%endif

%if !%{with doc} && !%{with test}
%description
Gtkdoc is a set of Python scripts that generates API reference
documentation in e.g DocBook, HTML or PDF format.  It can extract
documentation from source code comments in a manner similar to
Java-doc.  It is used to generate the documentation for GLib,
Gtk+, and GNOME.

%elif %{with doc}

%description
User manual for Gtkdoc

%else

%description
This package contains the test suite for Gtkdoc.
%endif

%if !%{with doc} && !%{with test}
%package mkpdf
Summary:        Gtkdoc PDF Generator
Supplements:    (gtk-doc and dblatex)
Requires:       %{name} = %{version}
Requires:       dblatex

%description mkpdf
PDF generator for Gtkdoc.
%endif

%if %{with doc}
%lang_package -n gtk-doc-manual
%endif

%prep
%autosetup -p1 -n gtk-doc-%{version}

%build
%if %{with doc}
%meson \
  -Dyelp_manual=true \
  -Dcmake_support=false \
  -Dtests=false
%elif %{with test}
%meson \
  -Dyelp_manual=false \
  -Dtests=true
%else
%meson \
  -Dyelp_manual=false \
  -Dtests=false
%endif
%meson_build

%install
%if %{with test}
# Test flavor does not install files
%elif %{with doc}
%meson_install --tags doc
%fdupes %{buildroot}%{_datadir}/help/[a-z]*
%find_lang gtk-doc-manual %{?no_lang_C}
%else
%meson_install
mkdir -p %{buildroot}%{_datadir}/gtk-doc/html
%python3_fix_shebang
%if %{suse_version} >= 1600
%python3_fix_shebang_path %{buildroot}%{_datadir}/gtk-doc/python/gtkdoc/*
%endif
%endif

%if %{with test}
%check
%meson_test
%endif

%if %{with test}
%files
%license COPYING

%elif %{with doc}
%files -n gtk-doc-manual
%license COPYING-DOCS
%doc %{_datadir}/help/C/gtk-doc-manual

%files -n gtk-doc-manual-lang -f gtk-doc-manual.lang

%else
%files
%license COPYING
%doc NEWS README.md
%{_bindir}/gtkdoc-*
%{_bindir}/gtkdocize
%exclude %{_bindir}/gtkdoc-mkpdf
%dir %{_datadir}/aclocal
%{_datadir}/aclocal/gtk-doc.m4
%{_datadir}/gtk-doc/
%exclude %{_datadir}/gtk-doc/python/gtkdoc/mkpdf*
%{_datadir}/pkgconfig/gtk-doc.pc
%dir %{_libdir}/cmake
%{_libdir}/cmake/GtkDoc

%files mkpdf
%{_bindir}/gtkdoc-mkpdf
%{_datadir}/gtk-doc/python/gtkdoc/mkpdf*
%endif

%changelog
