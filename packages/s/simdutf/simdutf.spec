#
# spec file for package simdutf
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


%define lib_ver 40.0.0
%define so_ver 40
Name:           simdutf
Version:        9.6.0
Release:        0
Summary:        Unicode validation and transcoding at billions of characters per second

License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/simdutf/simdutf
Source0:        %{name}-%{version}.tar.xz

BuildRequires:  c++_compiler
BuildRequires:  cmake
BuildRequires:  python3-base
Source1:        %{name}-tests-run

%description
Unicode (UTF8, UTF16, UTF32) validation and transcoding at billions of
characters per second using SSE2, AVX2, NEON, AVX-512.

%package -n lib%{name}%so_ver
Summary:        Shared libraries for %{name}

%description -n lib%{name}%so_ver
The package contains shared libraries.

%package devel
Summary:        Development files for %{name}
Requires:       lib%{name}%so_ver = %{version}

%description devel
The package contains libraries and header files for developing applications
that use %{name}.

%package tests
Summary:        Upstream test programs for %{name}
Requires:       lib%{name}%so_ver = %{version}-%{release}
Requires:       coreutils
Requires:       sed

%description tests
The upstream test programs for simdutf. They exercise the installed
libsimdutf shared library through its public C and C++ APIs. Run
/usr/libexec/simdutf-tests/run to execute them.

%prep
%autosetup -p1

%build
# Build the test programs a second time for installation. Upstream does
# not install them, and this tree omits the build-tree RPATH so the
# shipped binaries resolve the installed libsimdutf at run time.
src=$PWD
%{__cmake} -S . -B build-installed \
	-DCMAKE_BUILD_TYPE=Release \
	-DBUILD_SHARED_LIBS=ON \
	-DCMAKE_SKIP_BUILD_RPATH=ON \
	-DCMAKE_C_FLAGS="%{?build_cflags}%{!?build_cflags:%{optflags}} -fdebug-prefix-map=$src/build-installed=$src -fmacro-prefix-map=$src/=" \
	-DCMAKE_CXX_FLAGS="%{?build_cflags}%{!?build_cflags:%{optflags}} -fdebug-prefix-map=$src/build-installed=$src -fmacro-prefix-map=$src/=" \
	-DCMAKE_EXE_LINKER_FLAGS="%{?build_ldflags}" \
	-DSIMDUTF_BENCHMARKS=OFF \
	-DSIMDUTF_TOOLS=OFF
%{__cmake} --build build-installed %{?_smp_mflags}

%cmake \
	-DCMAKE_BUILD_TYPE=Release \
	-DSIMDUTF_BENCHMARKS=OFF \
	-DSIMDUTF_TOOLS=OFF
%cmake_build

%install
%cmake_install

# Install only the registered test programs that the build produced.
# The symbol checks (avoid_*) and check_feature_macros need the build
# tree and are left out.
ctest -N --test-dir build-installed | sed -n 's/^ *Test *#[0-9]*: *//p' > %{_builddir}/%{name}-ctest-tests.txt
mkdir -p %{buildroot}%{_libexecdir}/%{name}-tests/bin \
	%{buildroot}%{_libexecdir}/%{name}-tests/data
: > %{buildroot}%{_libexecdir}/%{name}-tests/tests.list
while IFS= read -r t; do
	src="build-installed/tests/$t"
	if [ -f "$src" ] && [ -x "$src" ]; then
		install -m 0755 "$src" "%{buildroot}%{_libexecdir}/%{name}-tests/bin/$t"
		echo "$t" >> "%{buildroot}%{_libexecdir}/%{name}-tests/tests.list"
	fi
done < %{_builddir}/%{name}-ctest-tests.txt
ntests=$(wc -l < "%{buildroot}%{_libexecdir}/%{name}-tests/tests.list")
[ "$ntests" -ge 80 ] || { echo "only $ntests test programs installed" >&2; exit 1; }
install -m 0644 build-installed/tests/validate_utf16_testcases.txt \
	"%{buildroot}%{_libexecdir}/%{name}-tests/data/validate_utf16_testcases.txt"
install -m 0755 %{SOURCE1} "%{buildroot}%{_libexecdir}/%{name}-tests/run"
grep -q '@SIMDUTF_LIBDIR@' "%{buildroot}%{_libexecdir}/%{name}-tests/run" || \
	{ echo "@SIMDUTF_LIBDIR@ not in run" >&2; exit 1; }
sed -i 's|@SIMDUTF_LIBDIR@|%{_libdir}|g' "%{buildroot}%{_libexecdir}/%{name}-tests/run"

%ldconfig_scriptlets -n lib%{name}%so_ver

%check
%ctest

%files -n lib%{name}%so_ver
%license LICENSE-APACHE
%doc AUTHORS README.md
%{_libdir}/lib%{name}.so.%{lib_ver}
%{_libdir}/lib%{name}.so.%{so_ver}

%files devel
%{_includedir}/%{name}*.h
%{_includedir}/%{name}
%{_libdir}/cmake/%{name}
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc

%files tests
%{_libexecdir}/%{name}-tests/

%changelog
