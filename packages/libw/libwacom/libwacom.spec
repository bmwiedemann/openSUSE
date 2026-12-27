#
# spec file for package libwacom
#
# Copyright (c) 2025 SUSE LLC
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

# library version from upstream meson.build
%define sover 9
Name:           libwacom
Version:        2.20.0
Release:        0
Summary:        Tablet description library
License:        HPND
URL:            https://linuxwacom.github.io/
Source0:        https://github.com/linuxwacom/libwacom/releases/download/libwacom-%{version}/libwacom-%{version}.tar.xz
Source1:        https://github.com/linuxwacom/libwacom/releases/download/libwacom-%{version}/libwacom-%{version}.tar.xz.sig
# Fetched from https://github.com/whot.gpg
Source2:        %{name}.keyring
Source3:        %{name}-tests-run
Source99:       baselibs.conf
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  meson >= 0.58.0
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  python3-libevdev
BuildRequires:  python3-pytest
BuildRequires:  python3-pyudev
BuildRequires:  pkgconfig(glib-2.0) >= 2.68
BuildRequires:  pkgconfig(gudev-1.0)
BuildRequires:  pkgconfig(libevdev) >= 1.7.0
BuildRequires:  pkgconfig(libxml-2.0)

%description
libwacom is a library to identify graphics tablets and their model-specific
features. It provides access to information such as "is this a built-in
on-screen tablet", "what is the size of this model", etc.

%package -n libwacom%{sover}
Summary:        Library to identify wacom tablets
Requires:       %{name}-data >= %{version}

%description -n libwacom%{sover}
libwacom is a library to identify graphics tablets and their model-specific
features. It provides easy access to information such as "is this a built-in
on-screen tablet", "what is the size of this model", etc. The name libwacom is
historical - it was originally developed for Wacom devices only but now
supports any graphics tablet from any vendor.

%package data
Summary:        Data files for libwacom, a table identification library

%description data
libwacom is a library to identify graphics tablets and their model-specific
features. It provides access to information such as "is this a built-in
on-screen tablet", "what is the size of this model", etc.

%package tools
Summary:        Command-line tools for libwacom
Requires:       python3-libevdev
Requires:       python3-pyudev

%description tools
libwacom is a library to identify graphics tablets and their model-specific
features.
This subpackage provides command-line utilities to query/update the database.

%package devel
Summary:        Header files for libwacom
Requires:       libwacom%{sover} = %{version}

%description devel
libwacom is a library to identify graphics tablets and their model-specific
features.
This subpackage provides the header files for the library.

%package tests
Summary:        Upstream testsuite for libwacom
Requires:       coreutils
Requires:       grep
Requires:       libwacom%{sover} = %{version}-%{release}
Requires:       python3
Requires:       python3-libevdev
Requires:       python3-pytest
Requires:       sed

%description tests
libwacom is a library to identify graphics tablets and their model-specific
features.
This subpackage provides the upstream testsuite, which runs against the
installed library and the installed tablet data files.
Run %{_libexecdir}/libwacom-tests/run to execute it.

%prep
%autosetup -p1

%build
%meson -Db_lto=true -Dtests=disabled
%meson_build

# Build the test programs in a second tree so the main build and the
# build-time test run stay unchanged. Upstream builds them behind -Dtests,
# but does not install them.
%{__meson} setup \
    --buildtype=plain \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --libexecdir=%{_libexecdir} \
    --bindir=%{_bindir} \
    --datadir=%{_datadir} \
    --sysconfdir=%{_sysconfdir} \
    --wrap-mode=nodownload \
    -Dtests=enabled \
    -Ddocumentation=disabled \
    %{_vpath_srcdir} test-build
%{__meson} compile -C test-build

%install
%meson_install

# Keep the literal shebang text below: the pattern matches upstream file
# content, it is not a path we emit (spec-cleaner macro-ifies it).
sed -e 's-#!/usr/bin/env python3-#!/usr/bin/python3-g' -i %{buildroot}%{_bindir}/*
find %{buildroot} -type f -name "*.la" -delete -print
%{python3_fix_shebang}

%fdupes %{buildroot}%{_datadir}/libwacom/layouts

# Install the upstream testsuite.
testsdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d "$testsdir/bin" "$testsdir/test"
for t in test-load test-dbverify test-tablet-validity test-stylus-validity test-ltversion; do
    install -m 0755 test-build/$t "$testsdir/bin/$t"
done
for f in __init__.py conftest.py test_libwacom.py test_data_files.py test_svg.py test_udev_rules.py; do
    install -m 0644 test/$f "$testsdir/test/$f"
done
# test_data_files.py is imported by pytest, not executed; drop its env
# shebang from the installed copy.
sed -i '1{/^#!/d}' "$testsdir/test/test_data_files.py"
if head -n1 "$testsdir/test/test_data_files.py" | grep -q '^#!'; then
    echo "test_data_files.py shebang not removed" >&2
    exit 1
fi
install -m 0755 %{SOURCE3} "$testsdir/run"
grep -q '^datadir="@DATADIR@"$' "$testsdir/run" || { echo "DATADIR placeholder missing in runner" >&2; exit 1; }
grep -q '^libdir="@LIBDIR@"$' "$testsdir/run" || { echo "LIBDIR placeholder missing in runner" >&2; exit 1; }
sed -i -e 's|^datadir="@DATADIR@"$|datadir="%{_datadir}/libwacom"|' \
       -e 's|^libdir="@LIBDIR@"$|libdir="%{_libdir}"|' "$testsdir/run"

%check
%meson_test

%ldconfig_scriptlets -n libwacom%{sover}

%files -n libwacom%{sover}
%license COPYING
%doc NEWS README.md
%{_libdir}/libwacom.so.%{sover}*

%files data
%license COPYING
%dir %{_datadir}/libwacom
%{_datadir}/libwacom/*.tablet
%{_datadir}/libwacom/*.stylus
%{_datadir}/libwacom/layouts/
%dir %{_udevrulesdir}
%{_udevrulesdir}/65-libwacom.rules
%dir %{_udevhwdbdir}
%{_udevhwdbdir}/65-libwacom.hwdb

%files tools
%license COPYING
%{_bindir}/libwacom-list-devices
%{_bindir}/libwacom-update-db
%{_bindir}/libwacom-show-stylus
%{_bindir}/libwacom-list-local-devices
%{_mandir}/man1/libwacom-list-devices.1%{?ext_man}
%{_mandir}/man1/libwacom-list-local-devices.1%{?ext_man}
%{_mandir}/man1/libwacom-show-stylus.1%{?ext_man}

%files devel
%license COPYING
%{_includedir}/libwacom-1.0/
%{_libdir}/*.so
%{_libdir}/pkgconfig/libwacom.pc

%files tests
%license COPYING
%{_libexecdir}/libwacom-tests/

%changelog
