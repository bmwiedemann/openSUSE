#
# spec file for package fmtools
#
# Copyright (c) 2025, Martin Hauke <mardnh@gmx.de>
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


Name:           fmtools
Version:        2.0.8
Release:        0
Summary:        FM radio tuner for V4L2 supported devices
License:        GPL-2.0-only
Group:          Productivity/Multimedia/Sound/Players
URL:            https://benpfaff.org/fmtools/
#Git-Clone:     https://repo.or.cz/fmtools.git
Source0:        https://benpfaff.org/fmtools/%{name}-%{version}.tar.gz
Source1:        https://benpfaff.org/fmtools/%{name}-%{version}.tar.gz.asc
Patch0:         fmtools-report-correct-version.patch
Source2:        fmtools-tests-run
BuildRequires:  autoconf
BuildRequires:  automake

%description
Command-line utilities for adjusting the frequency and volume and
muting of supported FM radio cards.

fm - control frequency, volume, mute/unmute of FM radio card
fmscan - scan FM band for radio stations

%package tests
Summary:        Upstream testsuite for %{name}
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       awk
Requires:       coreutils
Requires:       diffutils
Requires:       grep
Requires:       sed

%description tests
The upstream testsuite for fmtools. It drives the installed fm and
fmscan tools through their built-in test device, so no radio hardware
is needed.

Run %{_libexecdir}/fmtools-tests/run to run the tests.

%prep
%autosetup -p1

%build
autoreconf -fiv
%configure
%make_build
autom4te --language=autotest -I . -o testsuite testsuite.at

%install
%make_install
install -d %{buildroot}%{_libexecdir}/fmtools-tests
install -m 0755 testsuite %{buildroot}%{_libexecdir}/fmtools-tests/testsuite
install -m 0755 %{SOURCE2} %{buildroot}%{_libexecdir}/fmtools-tests/run
sed -i 's|@BINDIR@|%{_bindir}|g' %{buildroot}%{_libexecdir}/fmtools-tests/run
if grep -q '@BINDIR@' %{buildroot}%{_libexecdir}/fmtools-tests/run; then
    echo "@BINDIR@ was not substituted in the test runner" >&2
    exit 1
fi
expected=$(grep -h '^AT_SETUP' test-fm.at test-fmscan.at | wc -l)
sed -i "s|@EXPECTED@|$expected|g" %{buildroot}%{_libexecdir}/fmtools-tests/run
if grep -q '@EXPECTED@' %{buildroot}%{_libexecdir}/fmtools-tests/run; then
    echo "@EXPECTED@ was not substituted in the test runner" >&2
    exit 1
fi

%files
%license COPYING
%doc NEWS README
%{_bindir}/fm
%{_bindir}/fmscan
%{_mandir}/man1/fm.1%{?ext_man}
%{_mandir}/man1/fmscan.1%{?ext_man}

%files tests
%{_libexecdir}/fmtools-tests/
%license COPYING

%changelog
