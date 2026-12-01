#
# spec file for package crubit
#
# Copyright (c) 2025 SUSE LLC and contributors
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

%define ninja_version 1.13.2
%define esbuild_version 0.28.2
%define typescript_version 7.0.2

%define rust_system_version 1.99
%define rust_version 1.100.0
# define rust_target
%ifarch ppc64le
%global rustarch powerpc64le
%global rust_target powerpc64le-unknown-linux-gnu
%else
%global rustarch %{_arch}
%global rust_target %{_arch}-unknown-linux-gnu
%endif
%ifarch riscv64
%global rust_target riscv64gc-unknown-linux-gnu
%endif

Name:           crubit
Version:        0.20261106
Release:        0
Summary:        Crubit: C++/Rust Bidirectional Interop Tool
License:        BSD-3-Clause
URL:            https://github.com/google/crubit
#Source0:        %{name}-%{version}.tar.xz
Source0:        crubit.tar.xz
#Source1:        vendor.tar.xz
Source2:        crubit-rpmlintrc
Source3:        ninja-%{ninja_version}.tar.gz
Source4:        esbuild-%{esbuild_version}.tar.gz
Source5:        esbuild-%{esbuild_version}-vendor.tar.gz
Source6:        TypeScript-%{typescript_version}.tar.gz
Source7:        TypeScript-%{typescript_version}-vendor.tar.gz
Source8:        rustc-%{rust_version}-src.tar.xz
Patch1:         typescript_native_preview.patch
ExclusiveArch:  aarch64 x86_64 ppc64le riscv64
# LLVM version
%if 0%{?suse_version} >= 1699
# LLVM version
%define llvm_version 23
%define llvm_version_long 23.1
%define llvm_version_long_plus 23.2
%else
# LLVM version
%define llvm_version 21
%define llvm_version_long 21.1
%define llvm_version_long_plus 21.2
%endif

BuildRequires:  cmake
BuildRequires:  git-core
# rust to bootstrap
BuildRequires:  cargo%{rust_system_version}
BuildRequires:  rust%{rust_system_version}
#
BuildRequires:  clang%{llvm_version}
BuildRequires:  clang%{llvm_version}-devel
BuildRequires:  (libc++.so >= %{llvm_version_long} with libc++.so < %{llvm_version_long_plus})
BuildRequires:  (libc++1 >= %{llvm_version_long} with libc++1 < %{llvm_version_long_plus})
BuildRequires:  (libc++abi.so >= %{llvm_version_long} with libc++abi.so < %{llvm_version_long_plus})
BuildRequires:  (libc++abi1 >= %{llvm_version_long} with libc++abi1 < %{llvm_version_long_plus})
#!BuildIgnore:  gcc13-c++
#!BuildIgnore:  gcc%{gcc_version}-c++
#!BuildIgnore:  gcc-c++
BuildRequires:  lld%{llvm_version}
BuildRequires:  llvm%{llvm_version}
BuildRequires:  pkgconfig(openssl)
%if 0%{?suse_version} < 1600
BuildRequires:  libstdc++6
BuildRequires:  libstdc++6-devel-gcc15
%else
BuildRequires:  libstdc++-devel
%endif
BuildRequires:  golang(API)
BuildRequires:  golang-packaging

%description
Crubit is a bidirectional bindings generator for C++ and Rust, allowing users to:

Automatically reuse existing crates and headers: no IDL or glue code is necessary.
Call back and forth between Rust and C++ with no performance cost: no copies or heap allocations required.
Use idiomatic types from both Rust and C++, such as Vec, Result, Option, std::vector, std::unique_ptr, std::shared_ptr, and more!

This package collects chromium dependencies needed in higher/different versions than in the distribution

%prep
#setup -q -a 1
#rm -f rust-toolchain.toml
%setup -q -n crubit

# ninja
%if 0%{?suse_version} < 1600
tar xfp %{S:3} -C %{_builddir}
%endif

# esbuild
tar xfp %{S:4} -C %{_builddir}
tar xfp %{S:5} -C %{_builddir}

# typescript
tar xfp %{S:6} -C %{_builddir}
tar xfp %{S:7} -C %{_builddir}/TypeScript-%{typescript_version}/tsc
pushd %{_builddir}/TypeScript-%{typescript_version}/tsc/internal/bundled/libs
%patch -p2 -P1
popd

# rust for a nightly build including rustc-dev
tar xfp %{S:8} -C %{_builddir}

%build
export CC=clang-%{llvm_version}
export CXX=clang++-%{llvm_version}
%if 0%{?suse_version} < 1600
pushd %{_builddir}/ninja-%{ninja_version}
export CFLAGS="%{optflags}"
export CXXFLAGS="$CFLAGS"
python3 configure.py --bootstrap --verbose
popd
%endif

pushd %{_builddir}/esbuild-%{esbuild_version}
%goprep github.com/evanw/esbuild
%gobuild -mod=vendor ./cmd/esbuild
popd

pushd %{_builddir}/TypeScript-%{typescript_version}/tsc
%{goprep} github.com/microsoft/typescript-go
%{gobuild} -mod=vendor ./cmd/tsgo
popd

STAGE0_RUSTC="/usr/bin/rustc"
STAGE0_CARGO="/usr/bin/cargo"

for i in llvm-cov llvm-nm llvm-objcopy llvm-objdump llvm-profdata llvm-readobj llvm-size llvm-strip llvm-ar llvm-as llvm-dis llvm-link llc opt llubi ; do
sed -i -e "s@\"$i\"@\"$i-%{llvm_version}\"@" %{_builddir}/rustc-%{rust_version}-src/src/bootstrap/src/core/build_steps/dist.rs
sed -i -e "s@\"$i\"@\"$i-%{llvm_version}\"@" %{_builddir}/rustc-%{rust_version}-src/src/bootstrap/src/core/build_steps/compile.rs
done
# ==============================================================================
# 1. Configure rustc-1.100.0-src as a Nightly-Enabled Stage 2 Toolchain
# ==============================================================================
pushd %{_builddir}/rustc-%{rust_version}-src
cat > %{_builddir}/bootstrap-final.toml << EOF
change-id = 999999

[llvm]
download-ci-llvm = false
link-shared = true

[build]
rustc = "${STAGE0_RUSTC}"
cargo = "${STAGE0_CARGO}"
submodules = false
locked-deps = true
vendor = true
build-stage = 2
docs = false
compiler-docs = false
extended = false
tools = []
optimized-compiler-builtins = false

[rust]
channel = "nightly"
debuginfo-level = 0
dist-src = false
deny-warnings = false

[target.%{rust_target}]
llvm-config = "/usr/bin/llvm-config"
EOF

# ==============================================================================
# 2. Build and Install the Pristine Stage 2 Sysroot via Official Tarballs
# ==============================================================================
python3 x.py dist --stage 2 --skip-stage0-validation \
    --config %{_builddir}/bootstrap-final.toml \
    rust-std rustc rustc-dev

mkdir -p %{_builddir}/rust-sysroot
for tarball in build/dist/*.tar.xz; do
    tar xf "$tarball" -C build/dist/
done

for installer in build/dist/*/install.sh; do
    bash "$installer" --prefix=%{_builddir}/rust-sysroot --disable-ldconfig
done
popd

# ==============================================================================
export RUSTC="%{_builddir}/rust-sysroot/bin/rustc"
RUSTC_BOOTSTRAP=1 \
RUSTFLAGS="-Clink-args=-Wl,-z,origin -Clink-args=-Wl,-rpath,\$ORIGIN/../lib" \
${STAGE0_CARGO} build --offline --locked --release -p cc_bindings_from_rs --bin cc_bindings_from_rs

%install
%if 0%{?suse_version} < 1600
mkdir -p %buildroot/usr/lib64/crubit/ninja
install -m 0755 %{_builddir}/ninja-%{ninja_version}/ninja %buildroot/usr/lib64/crubit/ninja
%endif

mkdir -p %buildroot/usr/lib64/crubit/esbuild
install -m 0755 %{_builddir}/go/bin/esbuild %buildroot/usr/lib64/crubit/esbuild

mkdir -p %buildroot/usr/lib64/crubit/typescript
install -m 0755 %{_builddir}/go/bin/tsgo %buildroot/usr/lib64/crubit/typescript

mkdir -p %buildroot/usr/lib64/crubit/bin
mkdir -p %buildroot/usr/lib64/crubit/lib
install -m 0755 target/release/cc_bindings_from_rs %buildroot/usr/lib64/crubit/bin
cp -a %{_builddir}/rust-sysroot %buildroot/usr/lib64/crubit/
cp -a %{_builddir}/rust-sysroot/lib/librustc_driver* %buildroot/usr/lib64/crubit/lib

%files
%doc README.md
%license LICENSE
%dir %{_prefix}/lib64/crubit
%dir %{_prefix}/lib64/crubit/bin
%dir %{_prefix}/lib64/crubit/lib
%if 0%{?suse_version} < 1600
%{_prefix}/lib64/crubit/ninja
%endif
%{_prefix}/lib64/crubit/esbuild
%{_prefix}/lib64/crubit/typescript
%{_prefix}/lib64/crubit/rust-sysroot
%{_prefix}/lib64/crubit/bin/*
%{_prefix}/lib64/crubit/lib/*

%changelog
