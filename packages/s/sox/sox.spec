#
# spec file for package sox
#
# Copyright (c) 2024 SUSE LLC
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


%define soname 3
Name:           sox
Version:        14.4.2
Release:        0
Summary:        Sound Conversion Tools
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
URL:            https://sox.sourceforge.net
Source0:        http://downloads.sourceforge.net/project/sox/sox/%{version}/%{name}-%{version}.tar.bz2
Source1:        sox-tests.run
Patch0:         CVE-2017-11332.patch
Patch1:         CVE-2017-11359.patch
Patch2:         CVE-2017-15371.patch
Patch3:         CVE-2017-15642.patch
Patch4:         CVE-2017-11358.patch
Patch5:         CVE-2017-15370.patch
Patch6:         CVE-2017-15372.patch
Patch7:         CVE-2017-18189.patch
Patch8:         CVE-2019-13590.patch
Patch9:         CVE-2021-3643.patch
Patch10:        CVE-2021-23159.patch
Patch11:        CVE-2021-33844.patch
Patch12:        CVE-2021-40426.patch
Patch13:        CVE-2022-31650.patch
Patch14:        CVE-2022-31651.patch
Patch15:        CVE-2023-32627.patch
Patch16:        sox-gcc14.patch
BuildRequires:  file-devel
BuildRequires:  ladspa-devel
BuildRequires:  libgsm-devel
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(ao)
BuildRequires:  pkgconfig(flac)
BuildRequires:  pkgconfig(id3tag)
BuildRequires:  pkgconfig(libmp3lame)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libpulse-simple)
BuildRequires:  pkgconfig(mad)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(opencore-amrnb)
BuildRequires:  pkgconfig(opencore-amrwb)
BuildRequires:  pkgconfig(opusfile)
BuildRequires:  pkgconfig(sndfile)
BuildRequires:  pkgconfig(twolame)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(wavpack)
BuildRequires:  pkgconfig(zlib)

%description
SOX is intended to be the Swiss Army knife of sound processing tools.
It does many things, it just does not do them all well. Sooner or later
it will come in very handy. SOX is really only usable day-to-day if you
hide the wacky options with one-line shell scripts.

%package -n libsox%{soname}
Summary:        Sound Conversion Library

%description -n libsox%{soname}
SOX is intended to be the Swiss Army knife of sound processing tools.
It does many things, it just does not do them all well. Sooner or later
it will come in very handy. SOX is really only usable day-to-day if you
hide the wacky options with one-line shell scripts.

%package devel
Summary:        Sound Conversion Tools and Library
Requires:       libsox%{soname} = %{version}

%description devel
SOX is intended to be the Swiss Army knife of sound processing tools.
It does many things, it just does not do them all well. Sooner or later
it will come in very handy. SOX is really only usable day-to-day if you
hide the wacky options with one-line shell scripts.

%package tests
Summary:        Upstream testsuite for SoX
Requires:       coreutils
Requires:       diffutils
Requires:       findutils
Requires:       grep
Requires:       sed
Requires:       sox = %{version}-%{release}
Requires:       time

%description tests
The upstream regression testsuite for SoX. It converts generated signals
between the supported audio formats, checks that lossless conversions
round-trip and runs the upstream sample-conversion test program. Run
%{_libexecdir}/sox-tests/run to test the installed tools.

%prep
%autosetup -p1

%build
# --disable-stack-protector: upstream gcc_stack_protect.m4 would append
# -fstack-protector (basic), downgrading -fstack-protector-strong from %{optflags}
%configure \
  --disable-stack-protector \
  --without-oss \
  --disable-static \
  --with-distro=openSUSE
%make_build

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print

install -d %{buildroot}%{_libexecdir}/sox-tests/bin
install -m 0755 src/sox_sample_test %{buildroot}%{_libexecdir}/sox-tests/bin/
strip --strip-unneeded %{buildroot}%{_libexecdir}/sox-tests/bin/sox_sample_test
install -m 0755 src/tests.sh %{buildroot}%{_libexecdir}/sox-tests/
install -m 0644 src/testall.sh src/monkey.wav %{buildroot}%{_libexecdir}/sox-tests/
install -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/sox-tests/run
run=%{buildroot}%{_libexecdir}/sox-tests/run
grep -q '@BINDIR@' "$run" || { echo "@BINDIR@ not in $run" >&2; exit 1; }
grep -q '@LIBDIR@' "$run" || { echo "@LIBDIR@ not in $run" >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|; s|@LIBDIR@|%{_libdir}|' "$run"

%ldconfig_scriptlets -n libsox%{soname}

%files
%doc AUTHORS ChangeLog NEWS README
%{_bindir}/sox
%{_bindir}/play
%{_bindir}/rec
%{_bindir}/soxi
%{_mandir}/man1/play.1%{?ext_man}
%{_mandir}/man1/rec.1%{?ext_man}
%{_mandir}/man1/sox.1%{?ext_man}
%{_mandir}/man1/soxi.1%{?ext_man}
%{_mandir}/man7/soxeffect.7%{?ext_man}
%{_mandir}/man7/soxformat.7%{?ext_man}

%files -n libsox%{soname}
%license COPYING
%{_libdir}/libsox.so.%{soname}*

%files devel
%{_includedir}/*
%{_libdir}/libsox.so
%{_libdir}/pkgconfig/sox.pc
%{_mandir}/man3/libsox.3%{?ext_man}

%files tests
%license COPYING
%dir %{_libexecdir}/sox-tests
%dir %{_libexecdir}/sox-tests/bin
%{_libexecdir}/sox-tests/run
%{_libexecdir}/sox-tests/tests.sh
%{_libexecdir}/sox-tests/testall.sh
%{_libexecdir}/sox-tests/monkey.wav
%{_libexecdir}/sox-tests/bin/sox_sample_test

%changelog
