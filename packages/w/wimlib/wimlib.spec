#
# spec file for package wimlib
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


%define so_version 15
Name:           wimlib
Version:        1.14.5
Release:        0
Summary:        Library to extract, create, modify, and mount WIM files
License:        GPL-3.0-or-later AND LGPL-2.1-or-later AND MIT
Group:          Development/Libraries/C and C++
URL:            https://wimlib.net
Source:         https://wimlib.net/downloads/wimlib-%{version}.tar.gz
Source1:        wimlib-tests-run
Source9:        %name-rpmlintrc
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(fuse3)
BuildRequires:  pkgconfig(libntfs-3g)

%description
Tools to create, extract, modify, and mount files in the Windows Imaging Format
(WIM files).  These files are normally created by using the `imagex.exe' utility
on Windows, but this package contains an implementation of ImageX called
"wimlib-imagex".

%package -n wimtools
Summary:        Tools to create, extract, modify, and mount WIM files
Group:          System/Console
Requires:       fuse

%description -n wimtools
Tools to create, extract, modify, and mount files in the Windows Imaging Format
(WIM files).  These files are normally created by using the `imagex.exe' utility
on Windows, but this package contains an implementation of ImageX called
"wimlib-imagex".

%package devel
Summary:        Development files for wimlib
Group:          Development/Libraries/C and C++
Requires:       libwim%{so_version} >= %{version}

%description devel
Development files for wimlib

%package -n libwim%{so_version}
Summary:        Library to extract, create, modify, and mount WIM files
Group:          System/Libraries

%description -n libwim%{so_version}
wimlib is a C library for creating, extracting, modifying, and mounting files in
the Windows Imaging Format (WIM files).

%package tests
Summary:        Upstream functional testsuite for wimlib
Group:          System/Console
Requires:       attr
Requires:       coreutils
Requires:       diffutils
Requires:       fuse
Requires:       fuse3
Requires:       gawk
Requires:       grep
Requires:       ntfs-3g
Requires:       ntfsprogs
Requires:       sed
Requires:       tar
Requires:       util-linux
Requires:       wimtools = %{version}-%{release}

%description tests
Upstream functional tests for wimlib.  They exercise the installed
wimlib-imagex tools by capturing, applying, splitting, joining, exporting
and updating WIM files.  Run %{_libexecdir}/wimlib-tests/run to execute
them.  Tests that need FUSE, root or the NTFS tools are skipped when the
environment does not provide them.

%post -n libwim%{so_version} -p /sbin/ldconfig
%postun -n libwim%{so_version} -p /sbin/ldconfig

%prep
%autosetup -p1

%build
%configure \
	--disable-static \
	--with-ntfs-3g \
	--with-fuse \
	%{nil}

%make_build
%make_build tests/tree-cmp

%install
%make_install

sed -i '1 s,#!.*,#!/bin/bash,' %{buildroot}%{_bindir}/mkwinpeimg
rm %{buildroot}%{_libdir}/libwim.la

# Install the upstream testsuite in a source-tree-like layout.
tdir=%{buildroot}%{_libexecdir}/wimlib-tests
install -d "$tdir/tests" "$tdir/src"
install -m 0755 tests/test-imagex tests/test-imagex-capture_and_apply \
	tests/test-imagex-update_and_extract tests/test-imagex-mount \
	tests/test-imagex-ntfs "$tdir/tests/"
install -m 0644 tests/common_tests.sh tests/test_utils.sh "$tdir/tests/"
install -m 0644 tests/security_descriptor_*.bin \
	tests/security_descriptor_*.base64 "$tdir/tests/"
cp -r tests/wims tests/exclusionlists "$tdir/tests/"
install -m 0644 src/*.c "$tdir/src/"
install -m 0755 tests/tree-cmp "$tdir/tree-cmp"
install -m 0755 %{SOURCE1} "$tdir/run"

# Rewrite the build-tree paths to the installed ones.  Fail if a pattern
# disappears so an upstream rename does not silently break the tests.
for f in "$tdir"/tests/test-imagex*; do
	grep -q '^#!/usr/bin/env bash' "$f" ||
		{ echo "env bash shebang not in $f" >&2; exit 1; }
	sed -i '1s|^#!/usr/bin/env bash|#!/usr/bin/bash|' "$f"
done
f="$tdir/tests/test_utils.sh"
grep -q '\.\./\.\./wimlib-imagex' "$f" ||
	{ echo "wimlib-imagex reference not in $f" >&2; exit 1; }
sed -i 's|\.\./\.\./wimlib-imagex|%{_bindir}/wimlib-imagex|g' "$f"
for f in test-imagex-capture_and_apply test-imagex-update_and_extract \
	 test-imagex-mount test-imagex-ntfs; do
	f="$tdir/tests/$f"
	grep -q '\.\./tree-cmp' "$f" ||
		{ echo "tree-cmp reference not in $f" >&2; exit 1; }
	sed -i 's|\.\./tree-cmp|%{_libexecdir}/wimlib-tests/tree-cmp|g' "$f"
done

%files -n wimtools
%license COPYING COPYING.GPLv3 COPYING.LGPL
%doc NEWS.md README.md
%{_bindir}/mkwinpeimg
%{_bindir}/wim*
%{_mandir}/man1/*.1%{?ext_man}

%files devel
%{_libdir}/libwim.so
%{_includedir}/wimlib.h
%{_libdir}/pkgconfig/wimlib.pc

%files -n libwim%{so_version}
%license COPYING COPYING.GPLv3 COPYING.LGPL
%{_libdir}/libwim.so.*

%files tests
%license COPYING COPYING.GPLv3 COPYING.LGPL
%{_libexecdir}/wimlib-tests/

%changelog
