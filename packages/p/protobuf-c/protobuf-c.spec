#
# spec file for package protobuf-c
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2011 Pascal Bleser
# Copyright (c) 2024 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%define sover 1
Name:           protobuf-c
Version:        1.5.2
Release:        0
Summary:        C bindings for Google's Protocol Buffers
License:        BSD-3-Clause
Group:          Development/Tools/Other
URL:            https://github.com/protobuf-c/protobuf-c
Source:         https://github.com/protobuf-c/protobuf-c/releases/download/v%version/%name-%version.tar.gz
Source1:        protobuf-c-tests.run
Patch1:         0001-Fix-compilation-against-protobuf-v34.patch
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  c++_compiler
BuildRequires:  glibc-devel
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  protobuf-devel >= 22

%description
This package provides a code generator and runtime libraries to use Protocol
Buffers from pure C (not C++).

It uses a modified version of protoc called protoc-c.

%package -n libprotobuf-c%sover
Summary:        C bindings for Google's Protocol Buffers
Group:          System/Libraries

%description -n libprotobuf-c%sover
This package provides a code generator and runtime libraries to use Protocol
Buffers from pure C (not C++).

%package devel
Summary:        protobuf generator and headers
Group:          Development/Libraries/C and C++
Requires:       libprotobuf-c%sover = %version
Recommends:     (protobuf-devel >= 2.6.0 with protobuf-devel < 22)
Provides:       protobuf-c = %version-%release
Obsoletes:      protobuf-c <= %version-%release
Provides:       libprotobuf-c-devel = %version-%release
Obsoletes:      libprotobuf-c-devel <= %version-%release

%description devel
This package provides a code generator and runtime libraries to use Protocol
Buffers from pure C (not C++).

%package tests
Summary:        Upstream testsuite for protobuf-c
Requires:       libprotobuf-c%sover = %version-%release
Requires:       coreutils
Requires:       sed

%description tests
The upstream functional test programs for protobuf-c, built from the
same sources. Run them against the installed library with
%_libexecdir/protobuf-c-tests/run.

%prep
%autosetup -p1

%build
%{!?make_build:%define make_build make -O %{?_smp_mflags} V=1 VERBOSE=1}
autoreconf -fvi
%configure --disable-rpath --enable-static=no

%make_build

# Build the check_PROGRAMS without running the test suite. The tests
# subpackage runs them against the installed library.
%make_build check TESTS=

%install
%make_install
rm %buildroot/%_libdir/*.la

install -d "%buildroot/%_libexecdir/protobuf-c-tests/bin"
for p in \
	t/generated-code/test-generated-code \
	t/generated-code2/test-generated-code2 \
	t/generated-code3/test-generated-code3 \
	t/version/version \
	t/issue204/issue204 \
	t/issue220/issue220 \
	t/issue251/issue251 \
	t/issue330/issue330 \
	t/issue375/issue375 \
	t/issue440/issue440 \
	t/issue745/issue745 ; do
	name=${p##*/}
	src=
	for cand in "$(dirname "$p")/.libs/$name" "$p" ; do
		if [ -f "$cand" ] && head -c4 "$cand" | grep -q 'ELF' ; then
			src=$cand
			break
		fi
	done
	[ -n "$src" ] || { echo "no ELF test binary for $p" >&2; exit 1; }
	install -m755 "$src" "%buildroot/%_libexecdir/protobuf-c-tests/bin/$name"
	strip --strip-unneeded "%buildroot/%_libexecdir/protobuf-c-tests/bin/$name"
done
install -D -m755 %SOURCE1 "%buildroot/%_libexecdir/protobuf-c-tests/run"
sed -i 's|@LIBDIR@|%_libdir|g' "%buildroot/%_libexecdir/protobuf-c-tests/run"
grep -q '@LIBDIR@' "%buildroot/%_libexecdir/protobuf-c-tests/run" && \
	{ echo "@LIBDIR@ placeholder left in runner" >&2; exit 1; } || :

%check
make check

%ldconfig_scriptlets -n libprotobuf-c%sover

%files -n libprotobuf-c%sover
%license LICENSE
%_libdir/libprotobuf-c.so.%sover
%_libdir/libprotobuf-c.so.%sover.*

%files devel
%license LICENSE
%dir %_includedir/protobuf-c
%dir %_includedir/google
%dir %_includedir/google/protobuf-c
%_includedir/protobuf-c/*
%_includedir/google/protobuf-c/protobuf-c.h
%_bindir/protoc-c
%_bindir/protoc-gen-c
%_libdir/libprotobuf-c.so
%_libdir/pkgconfig/libprotobuf-c.pc

%files tests
%license LICENSE
%dir %_libexecdir/protobuf-c-tests
%dir %_libexecdir/protobuf-c-tests/bin
%_libexecdir/protobuf-c-tests/run
%_libexecdir/protobuf-c-tests/bin/*

%changelog
