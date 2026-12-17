#
# spec file for package SVT-AV1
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


Name:           SVT-AV1
%define lname libSvtAv1Enc4
Version:        4.3.0
Release:        0
Summary:        An AV1 decoder/encoder for video streams
License:        BSD-3-Clause-Clear
Group:          Productivity/Multimedia/Other
URL:            https://gitlab.com/AOMediaCodec/SVT-AV1
Source:         https://gitlab.com/AOMediaCodec/SVT-AV1/-/archive/v%version/SVT-AV1-v%version.tar.gz
Source1:        SVT-AV1-tests-run
Patch0:         SVT-AV1-tests-system-gtest.patch
BuildRequires:  cmake >= 3.16
BuildRequires:  fdupes
BuildRequires:  gcc-c++ >= 5.4.0
BuildRequires:  help2man
BuildRequires:  pkg-config
BuildRequires:  pkgconfig(gtest)
BuildRequires:  pkgconfig(libcpuinfo)
BuildRequires:  yasm
# broken package
# BuildRequires:  cpuinfo-devel
Provides:       bundled(fastfeat)
Provides:       bundled(safestringlib)
Exclusivearch:  aarch64 riscv64 x86_64

%description
The Scalable Video Technology for AV1 (SVT-AV1 Encoder and Decoder) is an
AV1-compliant encoder/decoder library core. The SVT-AV1 encoder development is
a work-in-progress targeting performance levels applicable to both VOD and Live
encoding / transcoding video applications. The SVT-AV1 decoder implementation
is targeting future codec research activities.

%package -n %lname
Summary:        An AV1 decoder/encoder for video streams
Group:          System/Libraries

%description -n %lname
The Scalable Video Technology for AV1 (SVT-AV1 Encoder and Decoder) is an
AV1-compliant encoder/decoder library core. The SVT-AV1 encoder development is
a work-in-progress targeting performance levels applicable to both VOD and Live
encoding / transcoding video applications. The SVT-AV1 decoder implementation
is targeting future codec research activities.

%package devel
Summary:        Development files for %name
Group:          Development/Libraries/C and C++
Requires:       %lname = %version

%description devel
An AV1 encoder for video streams from Intel.

This package contains the header files for svt-av1.

%package tests
Summary:        Upstream API tests for %name
Requires:       %lname = %version-%release
Requires:       coreutils
Requires:       sed

%description tests
Upstream API tests for the installed SVT-AV1 encoder library. Install the
package and run %_libexecdir/SVT-AV1-tests/run to exercise the public
encoder API of the installed libSvtAv1Enc.

%prep
%autosetup -p1 -n %name-v%version

#mitigate name collisions
mv third_party/safestringlib/LICENSE third_party/safestringlib/LICENSE.safestringlib
mv third_party/fastfeat/LICENSE third_party/fastfeat/LICENSE.fastfeat

rm -Rf third_party/googletest

%build
# ABI break, https://gitlab.com/AOMediaCodec/SVT-AV1/-/issues/2337
sv="$PWD/lib.v"
ver=$(echo %version | cut -d+ -f1)
echo "SVT_$ver { global: *; };" >"$sv"

%cmake \
	-DCMAKE_SHARED_LINKER_FLAGS:STRING="-Wl,--version-script=$sv" \
        -DNATIVE=OFF \
        -DSVT_AV1_LTO=ON \
        -DENABLE_AVX512=ON \
        -DSVT_AV1_PGO=ON
        # -DUSE_EXTERNAL_CPUINFO=ON \
        # cpuinfo cmake is broken, force fallback to pkg-config
%cmake_build

# Build the tests separately. BUILD_TESTING adds SVT_AV1_UNIT_TEST_BUILD
# to the library, so it must not touch the library that gets installed.
cd ..
%__cmake -S . -B build-tests \
	-DBUILD_TESTING=ON \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DCMAKE_OUTPUT_DIRECTORY="$PWD/Bin-tests/RelWithDebInfo" \
	-DCMAKE_SHARED_LINKER_FLAGS:STRING="-Wl,--version-script=$sv" \
        -DNATIVE=OFF \
        -DSVT_AV1_LTO=ON \
        -DENABLE_AVX512=ON \
        -DSVT_AV1_PGO=ON
%__cmake --build build-tests --target SvtAv1UnitTests SvtAv1ApiTests --parallel %{?_smp_build_ncpus}%{!?_smp_build_ncpus:4}

# Build the API test that we install. The binary must not carry a build-tree
# RPATH, so configure a separate tree with CMAKE_SKIP_BUILD_RPATH. It links
# libSvtAv1Enc by soname and finds the installed library at run time.
%__cmake -S . -B build-installed-tests \
	-DBUILD_TESTING=ON \
	-DCMAKE_BUILD_TYPE=RelWithDebInfo \
	-DCMAKE_C_FLAGS="%optflags" \
	-DCMAKE_CXX_FLAGS="%optflags" \
	-DCMAKE_EXE_LINKER_FLAGS="%{?build_ldflags}" \
	-DCMAKE_C_FLAGS_RELWITHDEBINFO:STRING="-O2 -g -DNDEBUG -ffile-prefix-map=$PWD=." \
	-DCMAKE_CXX_FLAGS_RELWITHDEBINFO:STRING="-O2 -g -DNDEBUG -ffile-prefix-map=$PWD=." \
	-DCMAKE_OUTPUT_DIRECTORY="$PWD/Bin-installed-tests/RelWithDebInfo" \
	-DCMAKE_SKIP_BUILD_RPATH=ON \
	-DCMAKE_SHARED_LINKER_FLAGS:STRING="-Wl,--version-script=$sv" \
        -DNATIVE=OFF \
        -DSVT_AV1_LTO=OFF \
        -DENABLE_AVX512=ON \
        -DSVT_AV1_PGO=OFF
%__cmake --build build-installed-tests --target SvtAv1ApiTests --parallel %{?_smp_build_ncpus}%{!?_smp_build_ncpus:4}

%install
%cmake_install

# Generate manpages
install -d -m0755 %buildroot/%_mandir/man1

LD_LIBRARY_PATH="%buildroot/%_libdir" \
help2man -N --help-option=-help --version-string=%version --no-discard-stderr "%buildroot/%_bindir/SvtAv1EncApp" >"%buildroot/%_mandir/man1/SvtAv1EncApp.1"

b="%buildroot/%_defaultdocdir/%name"
mkdir -p "$b"
cp -a Docs README.md "$b/"

install -d -m0755 "%buildroot/%_libexecdir/SVT-AV1-tests/bin"
install -m0755 Bin-installed-tests/RelWithDebInfo/SvtAv1ApiTests \
	"%buildroot/%_libexecdir/SVT-AV1-tests/bin/"
install -m0755 "%SOURCE1" "%buildroot/%_libexecdir/SVT-AV1-tests/run"
sed -i 's|@LIBDIR@|%_libdir|g' "%buildroot/%_libexecdir/SVT-AV1-tests/run"
if grep -q '@LIBDIR@' "%buildroot/%_libexecdir/SVT-AV1-tests/run"; then
	echo "@LIBDIR@ not substituted in the tests runner" >&2
	exit 1
fi

%fdupes %buildroot/%_prefix

%ldconfig_scriptlets -n %lname

%check
export LC_ALL=C.UTF-8
rm -f unit-*.log api.log
# The NEON PME SAD kernel returns different SAD and MV values from the
# C reference on aarch64. Skip that suite until the kernel is fixed,
# see bsc#1294350.
# dav1d_NEON/InvTxfm2dAddTest.svt_av1_inv_txfm_add triggers a stack buffer
# overflow on aarch64 ("stack smashing detected"), which aborts the test
# binary. Skip it until that is fixed upstream.
unit_filter="--gtest_filter=*"
%ifarch aarch64
unit_filter="--gtest_filter=-NEON/PmeSadLoopTest.*:dav1d_NEON/InvTxfm2dAddTest.*"
%endif
shards=%{?_smp_build_ncpus}%{!?_smp_build_ncpus:4}
[ "$shards" -gt 8 ] && shards=8
[ "$shards" -lt 4 ] && shards=4
pids=
i=0
while [ "$i" -lt "$shards" ]; do
    Bin-tests/RelWithDebInfo/SvtAv1UnitTests "$unit_filter" --gtest_shard_index=$i --gtest_total_shards=$shards >unit-$i.log 2>&1 &
    pids="$pids $!"
    i=$((i+1))
done
Bin-tests/RelWithDebInfo/SvtAv1ApiTests >api.log 2>&1 &
pids="$pids $!"
rc=0
for p in $pids; do
    wait "$p" || rc=1
done
cat unit-*.log api.log
[ "$rc" -eq 0 ]

%files -n %lname
%license LICENSE.md PATENTS.md third_party/fastfeat/LICENSE.fastfeat third_party/safestringlib/LICENSE.safestringlib
%_libdir/libSvtAv1Enc.so.*

%files
%_bindir/Svt*
%_mandir/man1/Svt*
%doc %_defaultdocdir/%name/

%files devel
%_libdir/libSvtAv1Enc.so
%_libdir/pkgconfig/*.pc
%_libdir/cmake/
%_includedir/svt-av1/

%files tests
%license LICENSE.md PATENTS.md
%_libexecdir/SVT-AV1-tests/

%changelog
