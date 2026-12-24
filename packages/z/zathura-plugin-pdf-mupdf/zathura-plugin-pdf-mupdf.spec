#
# spec file for package zathura-plugin-pdf-mupdf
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


%define realname zathura-pdf-mupdf
%if 0%{?suse_version} == 1600
%bcond_without gcc15
%endif
Name:           zathura-plugin-pdf-mupdf
Version:        2026.12.22
Release:        0
Summary:        Zathura PDF support through MuPDF
License:        Zlib
URL:            https://pwmt.org/projects/zathura-pdf-mupdf
Source0:        %{url}/download/%{realname}-%{version}.tar.xz
Source1:        %{url}/download/%{realname}-%{version}.tar.xz.asc
Source2:        %{realname}.keyring
# PATCH-FIX-UPSTREAM fix-open-document.patch https://github.com/pwmt/zathura-pdf-mupdf/commit/8b3067a038c6c0911fe0ed9f0252246304627403
Patch0:         fix-open-document.patch
BuildRequires:  AppStream
BuildRequires:  c_compiler
BuildRequires:  cmake
BuildRequires:  desktop-file-utils
BuildRequires:  meson >= 1.5
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(girara)
BuildRequires:  pkgconfig(glib-2.0)
# link against the shared MuPDF library (carries the system codec deps in its
# own NEEDED); the static libmupdf.a left them undefined at load (boo#1165273)
BuildRequires:  pkgconfig(mupdf) >= 1.26
BuildRequires:  pkgconfig(zathura) >= 2026.12.22
Requires:       zathura >= 2026.12.22
Conflicts:      zathura-plugin-pdf-poppler
Provides:       %{realname}-plugin
%if %{with gcc15}
BuildRequires:  gcc15
%endif

%description
Zathura-plugin-MupDF extends the document viewing support of Zathura to
PDF, EPUB and OpenXPS with the help of MuPDF rendering engine.

%prep
%autosetup -p1 -n %{realname}-%{version}

%build
%{?with_gcc15:export CC=gcc-15}
%meson
%meson_build

%install
%meson_install
find %{buildroot} -name '*.desktop' -delete -print

%check
%meson_test

%files -n %{name}
%license LICENSE
%doc AUTHORS
%dir %{_libdir}/zathura
%{_libdir}/zathura/libpdf-mupdf.so
%{_datadir}/metainfo/org.pwmt.%{realname}.metainfo.xml

%changelog
