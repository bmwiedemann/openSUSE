#
# spec file for package chromium-builddeps-rust1.100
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

%define rust_system_version 1.99
%define rust_version 1.100.1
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
#
Name:           chromium-builddeps-rust1.100
Version:        1.100.1
Release:        0
Summary:        Rust Nightly Rebuild From 1.100.1 For Chromium
License:        Apache-2.0 OR MIT
URL:            https://www.rust-lang.org
Source0:        https://static.rust-lang.org/dist/rustc-%{version}-src.tar.xz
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
%if %{?suse_version} < 1600
BuildRequires:  python311-base
%else
BuildRequires:  python3-base
%endif

%description
A rust build dedicated for building chromium, including nightly features and the rustc-dev component

%prep
%setup -q -n rustc-%{rust_version}-src

%build
export CC=clang-%{llvm_version}
export CXX=clang++-%{llvm_version}
export CFLAGS="%{optflags}"
export CXXFLAGS="$CFLAGS -std=c++20"
STAGE0_RUSTC="/usr/bin/rustc"
STAGE0_CARGO="/usr/bin/cargo"

for i in llvm-cov llvm-nm llvm-objcopy llvm-objdump llvm-profdata llvm-readobj llvm-size llvm-strip llvm-ar llvm-as llvm-dis llvm-link llc opt llubi ; do
sed -i -e "s@\"$i\"@\"$i-%{llvm_version}\"@" %{_builddir}/rustc-%{rust_version}-src/src/bootstrap/src/core/build_steps/dist.rs
sed -i -e "s@\"$i\"@\"$i-%{llvm_version}\"@" %{_builddir}/rustc-%{rust_version}-src/src/bootstrap/src/core/build_steps/compile.rs
done
# ==============================================================================
# 1. Configure rustc-1.100.1-src as a Nightly-Enabled Stage 2 Toolchain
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
%if %{?suse_version} < 1600
PYTHON=python3.11
%else
PYTHON=python3
%endif

export RUSTFLAGS="-Clinker=clang-%{llvm_version} -Clink-arg=-fuse-ld=lld-%{llvm_version}"
$PYTHON x.py dist --stage 2 --skip-stage0-validation \
    --config %{_builddir}/bootstrap-final.toml \
    rust-std rustc rustc-dev cargo rustfmt

mkdir -p %{_builddir}/rust-sysroot
for tarball in build/dist/*.tar.xz; do
    tar xf "$tarball" -C build/dist/
done

for installer in build/dist/*/install.sh; do
    bash "$installer" --prefix=%{_builddir}/rust-sysroot --disable-ldconfig
done
popd


%install
mkdir -p %buildroot/usr/lib64/chromium-build/lib
cp -a %{_builddir}/rust-sysroot %buildroot/usr/lib64/chromium-build/
cp -a %{_builddir}/rust-sysroot/lib/librustc_driver* %buildroot/usr/lib64/chromium-build/lib

%files
%doc README.md
%license COPYRIGHT LICENSE-APACHE LICENSE-MIT
%dir %{_prefix}/lib64/chromium-build
%dir %{_prefix}/lib64/chromium-build/lib
%{_prefix}/lib64/chromium-build/rust-sysroot
%{_prefix}/lib64/chromium-build/lib/*

%changelog
