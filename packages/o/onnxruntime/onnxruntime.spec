#
# spec file for package onnxruntime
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


%global flavor @BUILD_FLAVOR@%{nil}
%define archs x86_64 aarch64 ppc64le
%if "%{flavor}" == ""
%bcond_with python
%else
%define python python%{pyver}
# %%python_sitearch is hardcoded to the system-default python3, not the flavor
# being built, so override it with the flavor-specific platlib path. Otherwise
# the %%install cleanup and %%files reference the wrong site-packages directory
# for any flavor whose version differs from the default interpreter.
%define python_sitearch %{_libdir}/python%{pyver}/site-packages
%if "%{flavor}" == "python311"
%define pyver  3.11
%define pysuff 311
%if 0%{?suse_version} >= 1699
%define archs do-not-build
%endif
%elif "%{flavor}" == "python313"
%define pyver  3.13
%define pysuff 313
%elif "%{flavor}" == "python314"
%define pyver  3.14
%define pysuff 314
%else
%{error:Unknown flavor '%{flavor}'}
%endif
%bcond_without python
%endif
# WebGPU execution provider (Dawn, Vulkan backend on Linux): only built into the
# C++ library flavor, and only where Dawn's Vulkan backend is supported. The python
# flavors keep the plain CPU build.
%if %{without python}
%ifarch x86_64 aarch64
%bcond_without webgpu
%else
%bcond_with webgpu
%endif
%else
%bcond_with webgpu
%endif
%global sover   1
# ---------------------------------------------------------------------------
# Dependencies
# ---------------------------------------------------------------------------
# ONNX Runtime is validated against the dependency versions pinned in its
# cmake/deps.txt, but it supports consuming system libraries instead.  We take
# everything from system packages and bundle only the three dependencies
# openSUSE does not ship:
#
#   System:  protobuf21, abseil-cpp + re2, eigen3, flatbuffers, cpuinfo,
#            boost (mp11), nlohmann_json, ms-gsl, pybind11.
#   Bundled: date, onnx (C++), SafeInt.
#
# System libraries are selected with small system-*.patch files (see Patch*
# below) plus ONNX Runtime's FETCHCONTENT_TRY_FIND_PACKAGE_MODE=OPT_IN; the
# bundled three are pointed at by FETCHCONTENT_SOURCE_DIR_<name> in %%build, and
# FETCHCONTENT_FULLY_DISCONNECTED=ON makes any missing system dep fail the build
# instead of attempting a download.
#
# Telemetry is explicitly disabled in %%build.  Since 1.29.0 ONNX Runtime can
# also do telemetry on non-Windows platforms, via Microsoft's 1DS SDK
# (cpp_client_telemetry, which drags in curl + mbedTLS + a vendored sqlite/zlib).
# It is off by default upstream -- we pin it off so an upstream default flip
# cannot silently enable it.
# ---------------------------------------------------------------------------
%define date_ver        3.0.1
%define onnx_ver        1.23.2
%define safeint_ver     3.0.28
# eigen 5.0.1 release ORT pins (by commit) in cmake/deps.txt; bundled only on
# Leap/SLE (suse_version < 1699), whose system eigen is the older 3.4.0 release.
%define eigen_commit    bc3b39870ecb690a623a3f49149a358b95c5781d
%define eigen_ver       5.0.1
# WebGPU: Dawn (cmake/deps.txt) and the third-party sources it needs for the
# Vulkan backend (tools/fetch_dawn_dependencies.py) at the commits pinned in
# Dawn's own DEPS file for that tag. Re-derive all of these on every Dawn bump.
%define dawn_ver                20261013.193955
%define spirv_headers_commit    86f980c731e62ae4eaf383d320449d71687936bf
%define spirv_tools_commit      911d1eaf87fd7763b2365d7e339816fa31ec3f4b
%define vulkan_headers_commit   c46850864f4661461b0f6cb9922c058ffea4915e
%define vulkan_utility_commit   90738f6edfa19561a978fc5f97543ba37075ba9d
Name:           onnxruntime
Version:        1.32.0
Release:        0
Summary:        Cross-platform machine-learning inference and training accelerator
License:        Apache-2.0 AND MIT AND MPL-2.0 AND BSL-1.0 AND BSD-2-Clause AND BSD-3-Clause
URL:            https://github.com/microsoft/onnxruntime
Source0:        %{name}-%{version}.tar.zst
# -----------------------------------------------------------------------
# Bundled FetchContent dependencies (no network access in OBS).
# Only the deps openSUSE does not package are bundled; everything else comes
# from system libraries (see BuildRequires / %%build).
#
#   deps.txt name    →  FetchContent name  →  cmake variable
#   date             →  date               →  FETCHCONTENT_SOURCE_DIR_DATE
#   onnx             →  onnx               →  FETCHCONTENT_SOURCE_DIR_ONNX
#   safeint          →  safeint            →  FETCHCONTENT_SOURCE_DIR_SAFEINT
# -----------------------------------------------------------------------
# date (MIT)
Source11:       https://github.com/HowardHinnant/date/archive/refs/tags/v%{date_ver}.zip#/date-%{date_ver}.zip
# ONNX (Apache-2.0)
Source17:       https://github.com/onnx/onnx/archive/refs/tags/v%{onnx_ver}.zip#/onnx-%{onnx_ver}.zip
# SafeInt (MIT)
Source21:       https://github.com/dcleblanc/SafeInt/archive/refs/tags/%{safeint_ver}.zip#/SafeInt-%{safeint_ver}.zip
# eigen (MPL-2.0) -- used only on Leap/SLE 16.x, whose system eigen is the 3.4.0
# release; that predates the ArrayBase min/max<NaNPropagation> overloads ORT's
# element_wise_ops.cc needs (added on eigen's 3.4 branch after the 3.4.0 tag).
# Factory ships eigen 5.0 and keeps using the system package (see %%prep / %%build).
Source25:       https://github.com/eigen-mirror/eigen/archive/%{eigen_commit}/eigen-%{eigen_commit}.zip
# -----------------------------------------------------------------------
# WebGPU execution provider (only used when built --with webgpu).
# ORT pins Dawn in cmake/deps.txt and normally lets Dawn fetch its own third-party
# trees at configure time; neither works offline, so the sources are listed here
# and wired in via onnxruntime_CUSTOM_DAWN_SRC_PATH (which also makes ORT force
# DAWN_FETCH_DEPENDENCIES=OFF). Dawn is linked statically into libonnxruntime,
# as upstream does by default: it has no soname and no stable ABI, and ORT
# subclasses its C++ platform class and patches it privately, so a shared
# libwebgpu_dawn could serve no other consumer anyway.
# abseil-cpp is NOT bundled: Dawn reuses the system absl:: targets ORT already
# defines. Jinja2/MarkupSafe (code generators) come from the system python.
# -----------------------------------------------------------------------
# Dawn (BSD-3-Clause), includes Tint; also compiles in the RenderDoc API header
# (MIT) from its own third_party/renderdoc for the Vulkan backend
Source30:       https://github.com/google/dawn/archive/refs/tags/v%{dawn_ver}.zip#/dawn-%{dawn_ver}.zip
# SPIRV-Headers (MIT), compiled in
Source31:       https://github.com/KhronosGroup/SPIRV-Headers/archive/%{spirv_headers_commit}.zip#/SPIRV-Headers-%{spirv_headers_commit}.zip
# SPIRV-Tools (Apache-2.0): Dawn's configure step requires the tree, but nothing
# from it is compiled (ORT turns SPIR-V validation and the SPIR-V reader off)
Source32:       https://github.com/KhronosGroup/SPIRV-Tools/archive/%{spirv_tools_commit}.zip#/SPIRV-Tools-%{spirv_tools_commit}.zip
# Vulkan-Headers (Apache-2.0 OR MIT), compiled in
Source33:       https://github.com/KhronosGroup/Vulkan-Headers/archive/%{vulkan_headers_commit}.zip#/Vulkan-Headers-%{vulkan_headers_commit}.zip
# Vulkan-Utility-Libraries (Apache-2.0), compiled in
Source34:       https://github.com/KhronosGroup/Vulkan-Utility-Libraries/archive/%{vulkan_utility_commit}.zip#/Vulkan-Utility-Libraries-%{vulkan_utility_commit}.zip
Patch0:         gcc-false-positives.patch
Patch1:         system-pybind11.patch
# Drop ORT's exact-version gate on abseil so the system abseil-cpp can be used
Patch2:         abseil-system-version.patch
# Let ORT find the system eigen3 via find_package
Patch3:         system-eigen3.patch
# Take Boost/mp11 from the system instead of the bundled mp11 snapshot
Patch4:         system-mp11.patch
# Take flatbuffers from the system (alias shared target; schemas regenerated in %%build)
Patch5:         system-flatbuffers.patch
# Drop ORT's 4.0 version gate on GSL so the system ms-gsl can be used (its
# SameMajorVersion config rejects the 5.x Factory ships; without this,
# configure falls back to a disconnected download and fails)
Patch6:         system-gsl-version.patch
# Take cpuinfo from the system (upstream 1.31.0 dropped the FIND_PACKAGE_ARGS
# its Linux declare had in 1.29.0, so configure falls back to a disconnected
# download; the system cpuinfo already ships cpuinfo_deinitialize as in 1.29.0)
Patch7:         system-cpuinfo.patch
# abseil + re2 must be a matched pair (re2 is built against this abseil)
BuildRequires:  abseil-cpp-devel
BuildRequires:  cmake >= 3.28
BuildRequires:  cpuinfo-devel
BuildRequires:  execstack
BuildRequires:  fdupes
# flatbuffers-devel provides the headers, CMake config and /usr/bin/flatc
BuildRequires:  flatbuffers-devel
BuildRequires:  gcc-c++ >= 11
# Boost.Mp11 (header-only) + BoostConfig.cmake for find_package(Boost)
BuildRequires:  libboost_headers-devel
BuildRequires:  ms-gsl-devel
BuildRequires:  ninja
BuildRequires:  nlohmann_json-devel
BuildRequires:  pkgconfig
# Dependencies taken from system libraries instead of bundling (see deps
# comment above). protobuf21 pins the exact 21.12 the runtime needs and
# provides protoc; do NOT pull the default protobuf-devel (34.x).
BuildRequires:  protobuf21-devel
BuildRequires:  python3 >= 3.11
# python3-base guarantees the /usr/bin/python3 interpreter in the buildroot
# (the bare python3 meta does not ship it); used for the flatbuffers schema
# regeneration in %%build.
BuildRequires:  python3-base
BuildRequires:  unzip
BuildRequires:  zstd
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(zlib)
# re2 kept as plain -devel (not pkgconfig(re2)): it must stay visibly paired
# with abseil-cpp-devel above (re2 is built against this abseil).
BuildRequires:  re2-devel
# date/onnx/SafeInt are statically linked into the built libraries (the shared
# lib and the python extension); eigen too on Leap/SLE. Declared once here for
# bundled-library tracking.
Provides:       bundled(date) = %{date_ver}
Provides:       bundled(SafeInt) = %{safeint_ver}
Provides:       bundled(onnx) = %{onnx_ver}
%if %{with webgpu}
# Dawn (with Tint) is built from bundled sources into libonnxruntime (see its
# Provides: bundled(...) below). Its code generators need jinja2 + markupsafe.
BuildRequires:  patch
BuildRequires:  python3-Jinja2
BuildRequires:  python3-MarkupSafe
%endif
# MLAS only supports these architectures
ExclusiveArch:  %{archs}
# System eigen3: Factory ships 5.0, which has the min/max<NaNPropagation>
# ArrayBase overloads ORT needs. Leap/SLE 16.x ship only the eigen 3.4.0
# release, which predates them, so there we bundle ORT's pinned eigen 5.0.1
# instead (see Source25, %%prep and %%build) and do not require the system one.
%if 0%{?suse_version} >= 1699
# eigen3 kept as plain -devel (not pkgconfig(eigen3)): matches the header
# comment's system/bundled listing and keeps the Leap-conditional split below
# reviewable.
BuildRequires:  eigen3-devel
%endif
%if %{with python}
BuildRequires:  python%{pysuff}-devel
BuildRequires:  python%{pysuff}-numpy-devel
BuildRequires:  python%{pysuff}-packaging
BuildRequires:  python%{pysuff}-pip
BuildRequires:  python%{pysuff}-pybind11-devel
BuildRequires:  python%{pysuff}-setuptools
BuildRequires:  python%{pysuff}-wheel
%endif
%if 0%{?suse_version} < 1699
Provides:       bundled(eigen3) = %{eigen_ver}
%endif

%description
ONNX Runtime is a cross-platform inference and training machine-learning
accelerator. It is compatible with many popular ML/DNN frameworks,
including PyTorch, TensorFlow/Keras, scikit-learn, and more.

%if %{without python}
%package -n libonnxruntime%{sover}
Summary:        ONNX Runtime shared library
# date/onnx/SafeInt are statically linked into this library (see deps note above);
# eigen too on Leap/SLE.
%if %{with webgpu}
# WebGPU execution provider: Dawn (with Tint) and the Khronos headers it is
# compiled against are linked statically into this library.
Provides:       bundled(dawn) = %{dawn_ver}
Provides:       bundled(spirv-headers) = %{spirv_headers_commit}
Provides:       bundled(vulkan-headers) = %{vulkan_headers_commit}
Provides:       bundled(vulkan-utility-libraries) = %{vulkan_utility_commit}
# Dawn opens the Vulkan loader with dlopen, so rpm adds no dependency on it.
Recommends:     libvulkan1
%endif

%description -n libonnxruntime%{sover}
This package contains the ONNX Runtime shared library needed at runtime
by applications and language bindings.
%if %{with webgpu}

This build includes the WebGPU execution provider (Google's Dawn, Vulkan
backend). Running it on a GPU needs the Vulkan loader and a Vulkan driver,
for example libvulkan_intel, libvulkan_radeon or libvulkan_lvp (software).
%endif

%package devel
Summary:        Development files for ONNX Runtime
Requires:       libonnxruntime%{sover} = %{version}

%description devel
Header files, CMake config, and the unversioned shared library symlink
for developing applications against ONNX Runtime.
%endif

%if %{with python}
%package -n python%{pysuff}-onnxruntime
Summary:        Python %{pyver} bindings for ONNX Runtime
Requires:       python%{pysuff}-flatbuffers
# date/onnx/SafeInt are statically linked into the pybind extension (eigen too on
# Leap/SLE).
Requires:       python%{pysuff}-numpy
Requires:       python%{pysuff}-packaging
Requires:       python%{pysuff}-protobuf
Requires:       python%{pysuff}-sympy

%description -n python%{pysuff}-onnxruntime
Python %{pyver} bindings for ONNX Runtime. Provides the 'onnxruntime'
Python package for running ONNX models with high performance.
%endif

%prep
%autosetup -p1

# Leap/SLE (suse_version < 1699) carry older system libraries than Factory; two
# ONNX Runtime assumptions break there. Both branches are skipped on Factory/
# Tumbleweed, which keep the upstream behaviour unchanged.
%if 0%{?suse_version} < 1699
# (1) Protobuf: the SLFO protobuf21 packages ship no CMake config, unlike Factory's
# protobuf21-devel which provides cmake(protobuf). ONNX Runtime declares Protobuf
# with "FIND_PACKAGE_ARGS NAMES Protobuf protobuf", and the NAMES keyword forces
# find_package into config-only mode -- so on Leap detection fails and the
# (disconnected) FetchContent fallback aborts configure. Switch that one declare to
# CMake's module-mode FindProtobuf, which locates the standard-path protobuf Leap
# does ship (/usr/include/google/protobuf, %{_libdir}/libprotobuf.so, /usr/bin/protoc)
# and creates the expected protobuf::* targets.
sed -i 's|FIND_PACKAGE_ARGS NAMES Protobuf protobuf|FIND_PACKAGE_ARGS MODULE|' \
    cmake/external/onnxruntime_external_deps.cmake
# (2) Abseil: the hardcoded ABSEIL_LIBS list is generated for abseil 20250814 and
# names targets (e.g. absl::tracing_internal) that the older system abseil on Leap
# (20240722) does not provide, which fails the link/generate step. Prune any list
# entry whose target does not exist; the symbols those targets would carry are not
# referenced by the targets the older abseil does provide.
cat >> cmake/external/abseil-cpp.cmake <<'EOF'

# openSUSE (injected by the spec): drop ABSEIL_LIBS entries absent from the system abseil.
foreach(_absl_lib IN LISTS ABSEIL_LIBS)
  if(NOT TARGET ${_absl_lib})
    list(REMOVE_ITEM ABSEIL_LIBS ${_absl_lib})
  endif()
endforeach()
EOF
# (3) Eigen: Leap/SLE ship the eigen 3.4.0 release, which predates the ArrayBase
# min/max<NaNPropagation> overloads ORT's element_wise_ops.cc uses (added on
# eigen's 3.4 maintenance branch after the 3.4.0 tag, and present in the eigen
# 5.0.1 release ORT pins in cmake/deps.txt). Drop system-eigen3.patch's find so
# FetchContent builds the bundled eigen 5.0.1 instead (see %%build).
sed -i '/FIND_PACKAGE_ARGS NAMES Eigen3/d' cmake/external/eigen.cmake
%endif

mkdir _deps
# bundled deps openSUSE does not package: date, onnx, SafeInt
unzip -qo %{SOURCE11} -d _deps
unzip -qo %{SOURCE17} -d _deps
unzip -qo %{SOURCE21} -d _deps

# ONNX Runtime ships cmake/patches/onnx/onnx.patch and normally applies it through
# the onnx FetchContent PATCH_COMMAND.  Setting FETCHCONTENT_SOURCE_DIR_ONNX (see
# %%build) makes CMake skip the whole populate step -- patch step included -- so
# apply it by hand here with the same flags upstream uses (its newer hunks rely
# on --ignore-whitespace).  Its functional hunk drops .Deprecate() from the
# GroupNormalization-18 schema, which ONNX Runtime relies on.
patch --binary --ignore-whitespace -d _deps/onnx-%{onnx_ver} -p1 < cmake/patches/onnx/onnx.patch
%if 0%{?suse_version} < 1699
# eigen, bundled on Leap/SLE only (see the %%prep workaround block above)
unzip -qo %{SOURCE25} -d _deps
# As with onnx, FETCHCONTENT_SOURCE_DIR_EIGEN3 skips ORT's eigen patch step, so
# apply its SSE2 int64 compare fix by hand (its other eigen patch is s390x-only).
patch --binary --ignore-whitespace -d _deps/eigen-%{eigen_commit} -p1 < cmake/patches/eigen/sse2-pcmp-lt-int64-sign.patch
%endif

%if %{with webgpu}
# Dawn. Pointing onnxruntime_CUSTOM_DAWN_SRC_PATH at an unpacked tree (see %%build)
# makes ORT skip its FetchContent populate step, which is where it would normally
# apply cmake/patches/dawn/*.patch and where Dawn would fetch its own third-party
# trees from the network. So do both by hand, in the order ORT applies the patches.
unzip -qo %{SOURCE30} -d _deps
for p in dawn_destroy_buffer_on_destructor dawn_binskim safari_polyfill \
         dawn_device_lost_keepalive dawn_dxc_output_dir dawn_parallel_build_fix; do
    patch --binary --ignore-whitespace -d _deps/dawn-%{dawn_ver} -p1 < cmake/patches/dawn/${p}.patch
done
# ORT also drops Dawn's test tree (70k+ files that only slow down file scans)
rm -rf _deps/dawn-%{dawn_ver}/test
# Third-party trees at the commits Dawn's DEPS pins, laid out where
# tools/fetch_dawn_dependencies.py would put them (Dawn ships empty stubs there).
place_dawn_dep() {
    unzip -qo "$1" -d _deps/dawn-3p
    rm -rf "_deps/dawn-%{dawn_ver}/third_party/$3"
    mv "_deps/dawn-3p/$2" "_deps/dawn-%{dawn_ver}/third_party/$3"
}
place_dawn_dep %{SOURCE31} SPIRV-Headers-%{spirv_headers_commit}              spirv-headers/src
place_dawn_dep %{SOURCE32} SPIRV-Tools-%{spirv_tools_commit}                  spirv-tools/src
place_dawn_dep %{SOURCE33} Vulkan-Headers-%{vulkan_headers_commit}            vulkan-headers/src
place_dawn_dep %{SOURCE34} Vulkan-Utility-Libraries-%{vulkan_utility_commit}  vulkan-utility-libraries/src
rmdir _deps/dawn-3p
# License texts of everything Dawn compiles into libonnxruntime, under unique
# names for %%license.
mkdir -p _licenses
dawn_src=_deps/dawn-%{dawn_ver}
cp -p ${dawn_src}/LICENSE                                         _licenses/LICENSE.dawn
cp -p ${dawn_src}/third_party/renderdoc/LICENSE.md                _licenses/LICENSE.renderdoc.md
cp -p ${dawn_src}/third_party/spirv-headers/src/LICENSE           _licenses/LICENSE.spirv-headers
cp -p ${dawn_src}/third_party/vulkan-headers/src/LICENSE.md       _licenses/LICENSE.vulkan-headers.md
cp -p ${dawn_src}/third_party/vulkan-utility-libraries/src/LICENSE.md _licenses/LICENSE.vulkan-utility-libraries.md
%endif

%build
# System libraries are selected by ONNX Runtime's own
# FETCHCONTENT_TRY_FIND_PACKAGE_MODE=OPT_IN: every dependency that declares
# FIND_PACKAGE_ARGS upstream (protobuf, abseil, re2, eigen3, flatbuffers,
# cpuinfo, boost/mp11, nlohmann_json, ms-gsl) is taken from the system, helped by
# the system-*.patch files.  Only date, onnx and SafeInt are not packaged by
# openSUSE; those fall back to the bundled source in FETCHCONTENT_SOURCE_DIR_<n>.
# (On Leap/SLE 16.x, eigen joins that bundled set -- its system 3.4.0 is too old;
# see Source25 and the %%prep eigen note.)
# FETCHCONTENT_FULLY_DISCONNECTED=ON blocks network access, so a missing system
# dependency fails the build instead of being downloaded.

# Regenerate the flatbuffers schemas with the system flatc so the generated
# headers match the system flatbuffers runtime.
python3 onnxruntime/core/flatbuffers/schema/compile_schema.py --flatc %{_bindir}/flatc
python3 onnxruntime/lora/adapter_format/compile_schema.py --flatc %{_bindir}/flatc

%if %{with python}
export CXXFLAGS="${CXXFLAGS} -Wno-error=uninitialized"
%endif

%if %{with webgpu}
# Dawn's code generators import jinja2/markupsafe from the directory *containing*
# the paths given below (generator_lib.py appends "<path>/.."), so pointing them at
# the system site-packages copies is enough; no bundled copies needed.
dawn_jinja2_dir=$(python3 -c 'import jinja2, os; print(os.path.dirname(jinja2.__file__))')
dawn_markupsafe_dir=$(python3 -c 'import markupsafe, os; print(os.path.dirname(markupsafe.__file__))')
%endif

pushd cmake
# Needed for static->shared linking with LTO
%global _lto_cflags %{_lto_cflags} -ffat-lto-objects

# ONNX Runtime sets COMPILE_WARNING_AS_ERROR per target; newer GCC (15 on
# Tumbleweed) emits false positives (e.g. -Wfree-nonheap-object) that would
# abort the build, so disable warnings-as-errors for packaging (as NixOS does).
%cmake \
    --compile-no-warning-as-error \
    -DBUILD_SHARED_LIBS:BOOL=OFF \
    -DFETCHCONTENT_TRY_FIND_PACKAGE_MODE=OPT_IN \
    -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
    -DONNX_CUSTOM_PROTOC_EXECUTABLE=%{_bindir}/protoc \
    -DFETCHCONTENT_SOURCE_DIR_DATE=%{_builddir}/%{name}-%{version}/_deps/date-%{date_ver} \
    -DFETCHCONTENT_SOURCE_DIR_ONNX=%{_builddir}/%{name}-%{version}/_deps/onnx-%{onnx_ver} \
    -DFETCHCONTENT_SOURCE_DIR_SAFEINT=%{_builddir}/%{name}-%{version}/_deps/SafeInt-%{safeint_ver} \
%if 0%{?suse_version} < 1699
    -DFETCHCONTENT_SOURCE_DIR_EIGEN3=%{_builddir}/%{name}-%{version}/_deps/eigen-%{eigen_commit} \
%endif
%if %{with python}
    -Donnxruntime_ENABLE_DLPACK=OFF \
    -Donnxruntime_ENABLE_PYTHON=ON \
    -DPython_EXECUTABLE=%{_bindir}/python%{pyver} \
%else
    -Donnxruntime_ENABLE_PYTHON=OFF \
%endif
%if %{with webgpu}
    -Donnxruntime_USE_WEBGPU=ON \
    -Donnxruntime_BUILD_DAWN_SHARED_LIBRARY=OFF \
    -Donnxruntime_CUSTOM_DAWN_SRC_PATH=%{_builddir}/%{name}-%{version}/_deps/dawn-%{dawn_ver} \
    -DDAWN_JINJA2_DIR="${dawn_jinja2_dir}" \
    -DDAWN_MARKUPSAFE_DIR="${dawn_markupsafe_dir}" \
    -DDAWN_USE_WAYLAND=OFF \
    -DDAWN_WERROR=OFF \
%endif
    -Donnxruntime_BUILD_SHARED_LIB=ON \
    -Donnxruntime_BUILD_UNIT_TESTS=OFF \
    -Donnxruntime_BUILD_BENCHMARKS=OFF \
    -Donnxruntime_ENABLE_TRAINING=OFF \
    -Donnxruntime_USE_TELEMETRY=OFF \
    -Donnxruntime_USE_FULL_PROTOBUF=ON

%cmake_build
popd

%install
%if %{with python}
cp -a cmake/build/onnxruntime/* onnxruntime/
python%{pyver} -m pip install \
    --root=%{buildroot} \
    --prefix=%{_prefix} \
    --no-deps \
    --no-build-isolation \
    .

rm -rf %{buildroot}%{_bindir}
rm -f %{buildroot}%{python_sitearch}/onnxruntime/capi/libonnxruntime.so*
execstack -c %{buildroot}%{python_sitearch}/onnxruntime/capi/onnxruntime_pybind11_state.so
find %{buildroot}%{python_sitearch}/onnxruntime -name '*.so' -exec strip --strip-unneeded {} +
find %{buildroot}%{python_sitearch}/onnxruntime -name '*.py' -not -executable -exec sed -i '1{\@^#!/@d}' {} +
%fdupes %{buildroot}%{python_sitearch}
%else
pushd cmake
%cmake_install
popd
%ldconfig_scriptlets -n libonnxruntime%{sover}
%endif

%if %{without python}
%files -n libonnxruntime%{sover}
%license LICENSE
%if %{with webgpu}
%license _licenses/*
%endif
%doc ThirdPartyNotices.txt
%{_libdir}/libonnxruntime.so.%{sover}*

%files devel
%{_includedir}/onnxruntime/
%{_libdir}/libonnxruntime.so
%{_libdir}/libonnxruntime_providers_shared.so
%{_libdir}/cmake/onnxruntime/
%{_libdir}/pkgconfig/libonnxruntime.pc
%endif

%if %{with python}
%files -n python%{pysuff}-onnxruntime
%license LICENSE
%{python_sitearch}/onnxruntime/
%{python_sitearch}/onnxruntime-*.dist-info/
%endif

%changelog
