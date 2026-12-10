#
# spec file for package chromium-builddeps-crubit-20261030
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

Name:           chromium-builddeps-crubit-20261030
Version:        0.20261030
Release:        0
Summary:        Crubit: C++/Rust Bidirectional Interop Tool For Chromium Build
License:        Apache-2.0 WITH LLVM-exception AND (Apache-2.0 OR MIT)
URL:            https://github.com/google/crubit
Source0:        crubit.tar.xz
Source2:        chromium-builddeps-crubit-20261030-rpmlintrc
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
#!BuildIgnore:  libstdc++6-devel-gcc7
#!BuildIgnore:  gcc7
BuildRequires:  gcc15
%else
BuildRequires:  libstdc++-devel
%endif
BuildRequires:  chromium-builddeps-rust1.100

%description
Crubit is a bidirectional bindings generator for C++ and Rust, allowing users to:

Automatically reuse existing crates and headers: no IDL or glue code is necessary.
Call back and forth between Rust and C++ with no performance cost: no copies or heap allocations required.
Use idiomatic types from both Rust and C++, such as Vec, Result, Option, std::vector, std::unique_ptr, std::shared_ptr, and more!

This package collects chromium dependencies needed in higher/different versions than in the distribution

%prep
%setup -q -n crubit
clang_version="$(clang-%{llvm_version} --version | sed -n 's/clang version //p')"
if [[ $(echo ${clang_version} | cut -d. -f1) -lt 23 ]]; then
find -name "*.h" -print0 | xargs -0 sed -i -e "s@clang/AST/TypeBase.h@clang/AST/Type.h@"
find -name "*.cc" -print0 | xargs -0 sed -i -e "s@clang/AST/TypeBase.h@clang/AST/Type.h@"
find -name "*.h" -print0 | xargs -0 sed -i -e "s@clang/AST/NestedNameSpecifierBase.h@clang/AST/NestedNameSpecifier.h@"
find -name "*.cc" -print0 | xargs -0 sed -i -e "s@clang/AST/NestedNameSpecifierBase.h@clang/AST/NestedNameSpecifier.h@"
fi
cd ..
cp -a crubit crubit-source

%build
export CC=clang-%{llvm_version}
export CXX=clang++-%{llvm_version}
export CFLAGS="%{optflags}"
export CXXFLAGS="$CFLAGS -std=c++20"

export RUSTC="/usr/lib64/chromium-build/rust-sysroot/bin/rustc"
export CARGO="/usr/lib64/chromium-build/rust-sysroot/bin/cargo"

export CLANG_INCLUDE_PATH=/usr/include
export CLANG_LIB_STATIC_PATH=/usr/lib64

RFLAGS="-Clink-args=-Wl,-z,origin -Clink-args=-Wl,-rpath,\$ORIGIN/../lib"
RUFLAGS=$RFLAGS
%if 0%{?suse_version} < 1600
RUFLAGS="$RUFLAGS -Clinker=gcc-15"
%endif

RUSTC_BOOTSTRAP=1 \
RUSTFLAGS=$RUFLAGS \
${CARGO} build --offline --locked --release -p cc_bindings_from_rs --bin cc_bindings_from_rs

%install
mkdir -p %buildroot/usr/lib64/chromium-build/bin
install -m 0755 target/release/cc_bindings_from_rs %buildroot/usr/lib64/chromium-build/bin
cp -a ../crubit-source %buildroot/usr/lib64/chromium-build/crubit

%files
%doc README.md
%license LICENSE
%dir %{_prefix}/lib64/chromium-build
%dir %{_prefix}/lib64/chromium-build/bin
%{_prefix}/lib64/chromium-build/bin/*
%{_prefix}/lib64/chromium-build/crubit

%changelog
