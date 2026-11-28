#
# spec file for package 3270-fonts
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


Name:           3270-fonts
Version:        3.0.1
Release:        0
Summary:        Monospaced font based on IBM 3270 terminals
# Legal-Review-Notice: The Debian and Ubuntu logo glyphs in the SFD source
# (LGPL-3.0-or-later OR CC-BY-SA-3.0) are removed by generate_derived.pe
# before the fonts are generated; the shipped TTFs contain no logo glyphs.
License:        BSD-3-Clause OR OFL-1.1
URL:            https://github.com/rbanffy/3270font
Source0:        https://github.com/rbanffy/3270font/archive/refs/tags/v%{version}.tar.gz#/3270font-%{version}.tar.gz
BuildRequires:  fontforge
BuildRequires:  fontpackages-devel
BuildRequires:  make
BuildArch:      noarch
%reconfigure_fonts_prereq

%description
This font is derived from the x3270 font, which, in turn, was translated
from the one in Georgia Tech's 3270tool, which was itself hand-copied
from a 3270 terminal.

While looking reasonably close to its bitmap ancestors, this is a vector
font that looks good at any size. Its recommended use is, obviously, a
text terminal, same as nearly half a century ago.

%prep
%autosetup -n 3270font-%{version}

%build
%make_build font

%install
install -d %{buildroot}%{_ttfontsdir}
install -m 0644 build/3270-Regular.ttf \
    build/3270SemiCondensed-Regular.ttf \
    build/3270Condensed-Regular.ttf \
    %{buildroot}%{_ttfontsdir}
install -d %{buildroot}%{_datadir}/metainfo
install -m 0644 fonts-3270.metainfo.xml %{buildroot}%{_datadir}/metainfo

%check
# Same fontlint warning suppressions as upstream's ttftest target:
# 2 = self-intersecting glyph, 5 = missing points at extrema,
# 98 = self-intersecting glyph when FontForge is able to correct this.
fontlint build/3270-Regular.ttf
fontlint -w 2 -w 98 build/3270Condensed-Regular.ttf
fontlint -w 2 -w 5 build/3270SemiCondensed-Regular.ttf

%reconfigure_fonts_scriptlets

%files
%license LICENSE.txt
%doc README.md CHANGELOG.md
%{_ttfontsdir}/
%{_datadir}/metainfo/fonts-3270.metainfo.xml

%changelog
