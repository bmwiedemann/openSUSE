#
# spec file for package gphoto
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


Name:           gphoto
BuildRequires:  cdk-devel
BuildRequires:  libgphoto2-devel >= 2.5.17
BuildRequires:  libjpeg-devel
BuildRequires:  pkg-config
BuildRequires:  popt-devel
BuildRequires:  readline-devel
URL:            https://gphoto.sourceforge.io/
Summary:        A Digital Camera Utility
License:        GPL-2.0-or-later
Group:          Hardware/Camera
Version:        2.5.32
Release:        0
Source0:        https://downloads.sourceforge.net/project/gphoto/gphoto/%{version}/%{name}2-%{version}.tar.xz
Source1:        https://downloads.sourceforge.net/project/gphoto/gphoto/%{version}/%{name}2-%{version}.tar.xz.asc
Source2:        %name.keyring
Source3:        gphoto-tests-run
BuildRoot:      %{_tmppath}/%{name}-%{version}-build

%description
gPhoto (GNU Photo) is a command line tool for previewing, retrieving,
and capturing images from a range of supported digital cameras to your
local hard drive. It does not support digital cameras based on the USB
storage protocol, because those can be mounted by Linux directly. Find
the list of supported cameras at the following URL:

https://gphoto.sourceforge.io/proj/libgphoto2/support.php

or by running

gphoto2 --list-cameras

%package tests
Summary:        Upstream testsuite for gphoto
Requires:       bash
Requires:       coreutils
Requires:       diffutils
Requires:       gphoto = %{version}-%{release}
Requires:       sed
BuildArch:      noarch

%description tests
gPhoto (GNU Photo) is a command line tool for previewing, retrieving,
and capturing images from a range of supported digital cameras to your
local hard drive.

This package contains the upstream command line testsuite, which drives
the installed gphoto2 tool through the Directory Browse camera. Run
%{_libexecdir}/gphoto-tests/run to test the installed package.

%prep
mkdir -p ~/.config
%setup -q -n gphoto2-%{version}

%build
pkg-config --libs libgphoto2
export CFLAGS="$RPM_OPT_FLAGS -fPIE"
export LDFLAGS="-pie"
%configure	\
  --with-cdk-prefix=/usr		\
  --with-doc-dir=%{_defaultdocdir}/%{name}
make

%check
make check VERBOSE=1

%install
make DESTDIR=$RPM_BUILD_ROOT mandir=%{_mandir} install
mkdir -p $RPM_BUILD_ROOT/%{_defaultdocdir}/%{name}
mv $RPM_BUILD_ROOT/usr/share/doc/gphoto2/* $RPM_BUILD_ROOT/%{_defaultdocdir}/%{name}
%find_lang %{name}2

testsdir=%{buildroot}%{_libexecdir}/gphoto-tests
install -d "$testsdir/data"
install -d "$testsdir/staging/subdir1" "$testsdir/staging/subdir2"
install -m 0755 tests/testsuite "$testsdir/testsuite"
sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' "$testsdir/testsuite"
grep -q '^#!/bin/bash$' "$testsdir/testsuite" || {
	echo "unexpected testsuite interpreter in $testsdir/testsuite" >&2; exit 1; }
install -m 0755 %{SOURCE3} "$testsdir/run"
sed -i 's|__BINDIR__|%{_bindir}|' "$testsdir/run"
if grep -q '__BINDIR__' "$testsdir/run"; then
	echo "unsubstituted path placeholder in $testsdir/run" >&2
	exit 1
fi
install -m 0644 tests/data/*.param tests/data/*.result "$testsdir/data/"
install -m 0644 tests/staging/gphotobutton.jpg tests/staging/pop.wav \
	tests/staging/smalllogo.png tests/staging/xexif.jpg "$testsdir/staging/"
install -m 0644 tests/staging/subdir1/architecture.png "$testsdir/staging/subdir1/"

%files -f %{name}2.lang
%defattr(-,root,root)
%{_defaultdocdir}/%{name}
%{_prefix}/bin/gphoto2
%{_mandir}/man1/gphoto2.1*

%files tests
%{_libexecdir}/gphoto-tests

%changelog
