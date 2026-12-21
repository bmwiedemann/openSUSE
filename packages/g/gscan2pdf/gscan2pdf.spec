#
# spec file for package gscan2pdf
#
# Copyright (c) 2025 SUSE LLC and contributors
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


Name:           gscan2pdf
Version:        2.13.5
Release:        0
Summary:        Easy scan to PDF
License:        GPL-3.0-only
URL:            https://sourceforge.net/projects/gscan2pdf/
Source0:        https://sourceforge.net/projects/gscan2pdf/files/gscan2pdf/%{version}/gscan2pdf-%{version}.tar.xz
Source1:        https://sourceforge.net/projects/gscan2pdf/files/gscan2pdf/%{version}/gscan2pdf-%{version}.tar.xz.asc
Source9:        gscan2pdf.keyring
Source10:       gscan2pdf-tests.run
Source11:       gscan2pdf-tests.magick
# PATCH-FIX-UPSTREAM gscan2pdf-tests-fc-match.patch -- The first TTF from
# fc-list often lacks Cyrillic; select DejaVu Sans for the Cyrillic PDF test.
Patch0:         gscan2pdf-tests-fc-match.patch
BuildRequires:  fdupes
Requires:       perl-base = %{perl_version}
Requires:       unpaper
Requires:       perl(Config::General)
Requires:       perl(Data::UUID)
Requires:       perl(Date::Calc)
Requires:       perl(Exception::Class)
Requires:       perl(Filesys::Df)
Requires:       perl(Glib)
Requires:       perl(GooCanvas2)
Requires:       perl(Gtk3)
Requires:       perl(Gtk3::ImageView)
Requires:       perl(Gtk3::SimpleList)
Requires:       perl(Image::Magick)
Requires:       perl(Image::Sane)
Requires:       perl(List::MoreUtils)
Requires:       perl(Locale::Language)
Requires:       perl(Locale::gettext)
Requires:       perl(Log::Log4perl)
Requires:       perl(PDF::Builder)
Requires:       perl(Proc::ProcessTable)
Requires:       perl(Readonly)
Requires:       perl(Set::IntSpan)
Requires:       perl(Try::Tiny)
Requires:       typelib(GooCanvas) = 2.0
%if 0%{?sle_version} >= 150200 && 0%{?is_opensuse} || 0%{?sle_version} >= 150200 || 0%{?suse_version} > 1500
Requires:       typelib(GdkPixdata) = 2.0
%endif
Requires:       djvulibre
Requires:       pdftk
Requires:       tiff
Recommends:     gocr
Recommends:     tesseract-ocr
BuildArch:      noarch
%{perl_requires}

%description
A GUI to ease the process of producing a multipage PDF from a scan.

Features:
 * Compatible with any SANE-capable scanner
 * Crop, threshold & clean up scan
 * Reorder pages via DND
 * Write multi-page scan to PDF, DjVu or TIFF
 * Write single scans to any format supported by ImageMagick
 * Ocropus & tesseract support
 * Place OCR output at boundary boxes supplied by Ocropus
 * Incorporate PDF metadata in filename

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       ImageMagick-extra
Requires:       coreutils
Requires:       dejavu-fonts
Requires:       file
Requires:       fontconfig
Requires:       ghostscript
Requires:       gocr
Requires:       grep
Requires:       poppler-tools
Requires:       sane-backends
Requires:       sed
Requires:       tesseract-ocr
Requires:       tesseract-ocr-traineddata-eng
Requires:       xvfb-run
Requires:       perl(HTML::TokeParser)
Requires:       perl(IPC::System::Simple)
Requires:       perl(Sub::Override)
Requires:       perl(TAP::Parser)

%description tests
The upstream functional testsuite for %{name}, installed from the same
source as the program. It exercises the installed Perl modules together
with the external tools (ImageMagick, poppler, DjVuLibre, unpaper,
pdftk and sane).

Run them with:
  /usr/libexec/%{name}-tests/run

%lang_package

%prep
%autosetup -p1

%build
perl Makefile.PL INSTALLDIRS=vendor
%make_build

%install
%make_install
%perl_process_packlist
%find_lang %{name} %{?no_lang_C}
%fdupes %{buildroot}
mkdir -p %{buildroot}%{_libexecdir}/%{name}-tests/bin
cp -a t scanners %{buildroot}%{_libexecdir}/%{name}-tests/
install -m 0755 %{SOURCE10} %{buildroot}%{_libexecdir}/%{name}-tests/run
install -m 0755 %{SOURCE11} %{buildroot}%{_libexecdir}/%{name}-tests/bin/magick
grep -q '@BINDIR@' %{buildroot}%{_libexecdir}/%{name}-tests/bin/magick || exit 1
sed -i 's|@BINDIR@|%{_bindir}|' %{buildroot}%{_libexecdir}/%{name}-tests/bin/magick
%fdupes %{buildroot}%{_libexecdir}/%{name}-tests

%files
%doc %{_datadir}/help/C/%{name}/
%license LICENCE
%{_bindir}/gscan2pdf
%{_datadir}/%{name}/
%dir %{_datadir}/metainfo
%{_datadir}/metainfo/net.sourceforge.gscan2pdf.appdata.xml
%{_datadir}/applications/net.sourceforge.gscan2pdf.desktop
%{_datadir}/pixmaps/gscan2pdf.svg
%{_mandir}/man1/gscan2pdf.1p%{?ext_man}
%{perl_vendorlib}/Gscan2pdf/

%files tests
%{_libexecdir}/%{name}-tests/

%files lang -f %{name}.lang

%changelog
