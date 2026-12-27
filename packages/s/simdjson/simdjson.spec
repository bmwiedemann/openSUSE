#
# spec file for package simdjson
#
# Copyright (c) 2026 SUSE LLC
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

# Sync with SIMDJSON_LIB_SOVERSION in CMakeLists.txt
%define sover 33
# Commit of https://github.com/simdjson/simdjson-data used by the tests
%define data_commit 351949906abde446f0314bf79606fb5d884f5be7
Name:           simdjson
Version:        4.6.11
Release:        0
Summary:        Parsing gigabytes of JSON per second
License:        Apache-2.0 AND MIT
URL:            https://github.com/simdjson/simdjson
Source:         https://github.com/simdjson/simdjson/archive/refs/tags/v%{version}.tar.gz
Source1:        https://github.com/simdjson/simdjson-data/archive/%{data_commit}.zip
Source2:        simdjson-tests-run
Source99:       simdjson.rpmlintrc
# PATCH-FIX-OPENSUSE simdjson-tests-offline.patch -- build the developer test tree offline from the packaged simdjson-data
Patch0:         simdjson-tests-offline.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  unzip

%description
JSON is everywhere on the Internet. Servers spend a lot of time parsing it.
The simdjson library uses commonly available SIMD instructions and
microparallel algorithms to parse JSON 4x faster than RapidJSON and 25x
faster than JSON for Modern C++.

%package -n libsimdjson%{sover}
Summary:        Parsing gigabytes of JSON per second

%description -n libsimdjson%{sover}
JSON is everywhere on the Internet. Servers spend a lot of time parsing it.
The simdjson library uses commonly available SIMD instructions and
microparallel algorithms to parse JSON 4x faster than RapidJSON and 25x
faster than JSON for Modern C++.

%package devel
Summary:        Development files for simdjson
Requires:       libsimdjson%{sover} = %{version}

%description devel
The simdjson-devel package contains libraries and header files for
developing applications that use simdjson.

# The test suite needs C++17 std::charconv, which Leap 15 gcc 7 lacks.
%if 0%{?suse_version} > 1500
%package tests
Summary:        Upstream testsuite for simdjson
License:        Apache-2.0 AND MIT
Requires:       coreutils
Requires:       sed

%description tests
The upstream simdjson functional test programs (DOM and OnDemand APIs)
and their test data, built against this version of the library.
Run /usr/libexec/simdjson-tests/run to test the installed library.
%endif

%prep
%autosetup -p1
unzip -q %{SOURCE1}

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON
%cmake_build

%if 0%{?suse_version} > 1500
# Build the upstream developer test programs in a separate tree. Developer
# mode needs to download its test data and helpers; the patch makes it use
# the packaged simdjson-data and the installed data path instead.
cd %{_builddir}/%{name}-%{version}
# -g0 keeps the test sources out of simdjson-debugsource; rpm still splits
# the test debug info into simdjson-tests-debuginfo (and a dwz simdjson-debuginfo).
tests_flags="%{optflags} -g0 -fdebug-prefix-map=%{_builddir}/%{name}-%{version}=."
if echo 'int main(void){return 0;}' | c++ $tests_flags -ffile-prefix-map=x=y -x c++ -c -o /dev/null - 2>/dev/null; then
  tests_flags="$tests_flags -ffile-prefix-map=%{_builddir}/%{name}-%{version}=."
fi
cmake -S . -B test-build \
  -DCMAKE_BUILD_TYPE=Release \
  -DBUILD_SHARED_LIBS=ON \
  -DCMAKE_C_FLAGS="$tests_flags" \
  -DCMAKE_CXX_FLAGS="$tests_flags" \
  -DCMAKE_SKIP_BUILD_RPATH=ON \
  -DSIMDJSON_DEVELOPER_MODE=ON \
  -DSIMDJSON_ALLOW_DOWNLOADS=OFF \
  -DSIMDJSON_COMPETITION=OFF \
  -DSIMDJSON_SINGLEHEADER=OFF \
  -DSIMDJSON_GOOGLE_BENCHMARKS=OFF \
  -DSIMDJSON_DISTRO_OFFLINE_TESTS=ON \
  -DSIMDJSON_INSTALLED_TEST_DATADIR=%{_libexecdir}/simdjson-tests/data
cmake --build test-build --target all_tests --parallel 4
%endif

%install
%cmake_install

%if 0%{?suse_version} > 1500
srcroot="%{_builddir}/%{name}-%{version}"
testdir="$srcroot/test-build/tests"
bindir="%{buildroot}%{_libexecdir}/simdjson-tests/bin"
install -d "$bindir"
# Derive the runtime test programs from CMake's test registry: an
# add_test(<name> "<name>") entry means this build produced that binary
# in the directory holding the generated CTestTestfile.cmake. This keeps
# the set compiler dependent: tests/dom/CMakeLists.txt registers
# ranges_test only for gcc >= 14 / clang >= 15, so Leap 16 (gcc 13)
# builds 63 programs while Tumbleweed and Factory build 64.
count=0
for ct in $(find "$testdir" -name CTestTestfile.cmake); do
  dir=${ct%/CTestTestfile.cmake}
  for name in $(sed -n 's/^add_test(\([A-Za-z0-9_]*\) "\1".*/\1/p' "$ct"); do
    if [ ! -x "$dir/$name" ]; then
      echo "registered simdjson test $name has no binary in $dir" >&2
      exit 1
    fi
    install -m 0755 "$dir/$name" "$bindir/"
    count=$((count + 1))
  done
done
# Floor for the current suite; a removal below this means a broken scan.
test "$count" -ge 63 || {
  echo "found only $count simdjson test programs, expected at least 63" >&2
  exit 1
}

install -d %{buildroot}%{_libexecdir}/simdjson-tests/data
cp -a "$srcroot/simdjson-data-%{data_commit}/jsonexamples" \
      "$srcroot/simdjson-data-%{data_commit}/jsonchecker" \
      %{buildroot}%{_libexecdir}/simdjson-tests/data/
# Drop the data repo build files and the generator assets no test reads.
rm -rf %{buildroot}%{_libexecdir}/simdjson-tests/data/jsonexamples/generated
find %{buildroot}%{_libexecdir}/simdjson-tests/data -name CMakeLists.txt -delete
install -m 0644 "$srcroot/simdjson-data-%{data_commit}/jsonchecker/minefield/LICENSE" \
        "$srcroot/LICENSE-minefield"

install -m 0755 %{SOURCE2} %{buildroot}%{_libexecdir}/simdjson-tests/run
sed -i 's|@LIBDIR@|%{_libdir}|' %{buildroot}%{_libexecdir}/simdjson-tests/run
grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/simdjson-tests/run && {
  echo "@LIBDIR@ was not substituted in the runner" >&2
  exit 1
}
%endif

%check
# Upstream's own suite builds only under SIMDJSON_DEVELOPER_MODE, which fetches
# test dependencies over the network (CPM) — unavailable in the build sandbox.
# Smoke-test the freshly built library instead.
cat > smoke.cc <<'EOF'
#include <cstdint>
#include <iostream>
#include "simdjson.h"
using namespace simdjson;
int main() {
  dom::parser parser;
  dom::element doc = parser.parse("[1,2,3]"_padded);
  int64_t v0 = doc.at(0);
  int64_t v2 = doc.at(2);
  if (v0 != 1 || v2 != 3) { std::cerr << "bad values" << std::endl; return 1; }
  std::cout << "smoke ok" << std::endl;
  return 0;
}
EOF
g++ %{optflags} -I singleheader smoke.cc -o smoke -L%{buildroot}%{_libdir} -lsimdjson -Wl,-rpath,%{buildroot}%{_libdir}
./smoke

%files -n libsimdjson%{sover}
%license LICENSE LICENSE-MIT
%{_libdir}/libsimdjson.so.%{sover}*

%files devel
%license LICENSE LICENSE-MIT
%doc README.md
%{_includedir}/simdjson.h
%{_libdir}/libsimdjson.so
%{_libdir}/cmake/simdjson/
%{_libdir}/pkgconfig/simdjson.pc

%if 0%{?suse_version} > 1500
%files tests
%license LICENSE LICENSE-MIT LICENSE-minefield
%{_libexecdir}/simdjson-tests/
%endif

%ldconfig_scriptlets -n libsimdjson%{sover}

%changelog
