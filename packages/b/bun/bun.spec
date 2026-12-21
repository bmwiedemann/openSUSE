#
# spec file for package bun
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


# 1.4.0 is the first release written in Rust (1.3.14 was the last in Zig).
# git_commit is the bun-v1.5.0 tag peel (9749a871a), used as GIT_SHA for
# bun --revision; it is not part of the RPM version.
%define git_commit 9749a871ac9f4fec0bc51eea60116890314e5e37
%define git_short 9749a871a
# WebKit revision Source1 was made from (read out of the tarball by
# bun_webkit); since 1.5.0 upstream pins an autobuild-<commit> tag:
# autobuild-98ba5155977261a0fdb17431816ab17b7fff031b
# The SQLite amalgamation in Bun's tree. Used for both the bundled() Provides
# and the %%check that asserts it against sqlite_version(), so the two cannot
# drift apart on a version bump.
%define bundled_sqlite 3.54.1
%define bootstrap_version 1.4.5
%define dl_boot https://github.com/oven-sh/bun/releases/download/bun-v%{bootstrap_version}
# Building Bun requires an existing Bun for its code-generation steps. The
# distribution's Bun is used by default; --with bootstrap builds with the
# upstream binary (Source100/101) where there is none.
%bcond_with bootstrap
# Bun pins a Rust nightly, but every unstable feature it uses is present in the
# Rust that Factory ships; only the nightly gate is missing. Rather than
# packaging a dated nightly snapshot, build with the distribution compiler and
# open the gate, which is what rustc's own bootstrap does.
%bcond_with rust_nightly
# WebKit (JavaScriptCore) is Bun's JavaScript engine. Upstream publishes
# prebuilt WebKit tarballs; this builds it from source instead, which is much
# slower but keeps the package free of foreign binaries.
%bcond_without webkit_source
Name:           bun
Version:        1.5.0
Release:        0
Summary:        Fast all-in-one JavaScript runtime and toolkit
# One static binary: the tag covers everything in the bundled() Provides below
# (JavaScriptCore/tinycc LGPL, Servo MPL-2.0, SQLite blessing, ISC lint/fmt ports).
#
# LGPL-2.1 section 6 is satisfied by shipping the engine's source: WebKit is
# Source1 and is part of the src.rpm.
License:        Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND IJG AND ISC AND LGPL-2.1-or-later AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib AND blessing
URL:            https://bun.sh/
Source0:        https://github.com/oven-sh/bun/archive/refs/tags/bun-v%{version}.tar.gz#/%{name}-%{version}.tar.gz
# JavaScriptCore source. Upstream's fork, at the revision Bun is developed
# against; not fetched by Bun's dependency machinery, which expects a manual
# clone. Produced by the bun_webkit generator.
Source1:        webkit-%{version}.tar.zst
# The C and C++ dependencies Bun downloads while building, in the
# content-addressed layout scripts/build/download.ts reads.
Source2:        bun-prefetch-%{version}.tar.zst
# Rust crates, from cargo vendor.
Source3:        bun-vendor-%{version}.tar.zst
# npm packages the code generators need.
Source4:        bun-node-modules-%{version}.tar.zst
# The generators for the four sources above. Not built and not installed: they
# are run by the maintainer on a version bump, not by the package. Kept here so
# that the generated sources can be reproduced from what the package ships.
Source5:        bun_prefetch
Source6:        bun-deps.mjs
Source7:        bun_webkit
# How to run them, and what each generated source contains.
Source8:        README.SUSE-maint
# A record of what Source2 and Source1 contain, so that they can be audited
# without being unpacked. Not used by the build.
Source9:        bun-prefetch.manifest
Source10:       webkit.revision
# Bootstrap binaries. Not shipped and not installed: unpacked in %%prep and
# used during %%build only. Checksums are in Source8.
Source100:      %{dl_boot}/bun-linux-x64-baseline.zip
Source101:      %{dl_boot}/bun-linux-aarch64.zip
NoSource:       100
NoSource:       101
# Legal-Review-Notice: Source100 and Source101 are prebuilt Bun binaries from
# upstream's release; never installed, shipped or linked into the result.
# - Used only with --with bootstrap when no distribution Bun exists; the
#   default build uses the distribution's Bun.
# - NoSource keeps them out of the src.rpm, published with the package
#   sources; same arrangement as rust, sbcl, fpc, ghc and deno.
# - Otherwise post-build-checks would delete the debuginfo and debugsource
#   packages (post-build-checks/checks/50-check-debuginfo).
#KEEP NOSOURCE DEBUGINFO

# PATCH-FIX-OPENSUSE bun-offline-build.patch mpluskal@suse.com -- offline builds: cargo --offline from the vendored tree and a no-op bun_install edge (node_modules is supplied populated, no network in the build)
Patch0:         bun-offline-build.patch
# PATCH-FIX-OPENSUSE bun-unknown-lint.patch mpluskal@suse.com -- allow unknown_lints beside suspicious_runtime_symbol_definitions, which the shipped compiler does not know yet; the workspace denies warnings
Patch1:         bun-unknown-lint.patch
# PATCH-FIX-OPENSUSE bun-uniform-dwarf.patch mpluskal@suse.com -- DWARF 5 without accelerator tables from rustc, so debugedit can split the debuginfo package
Patch2:         bun-uniform-dwarf.patch
# PATCH-FIX-OPENSUSE bun-webkit-no-type-units.patch mpluskal@suse.com -- -fno-debug-types-section: type units leave orphan .debug_str_offsets entries that debugedit asserts on
Patch3:         bun-webkit-no-type-units.patch
# PATCH-FIX-OPENSUSE bun-rust-type-info.patch mpluskal@suse.com -- call the type_id compiler intrinsic directly; shipped compilers lack a working type_info::of for the reflected types
Patch4:         bun-rust-type-info.patch
# PATCH-FIX-OPENSUSE bun-rust-optimize-attribute.patch mpluskal@suse.com -- declare optimize_attribute in the 14 crates using #[optimize(size)]; upstream's nightly accepts it bare, the shipped compiler does not
Patch5:         bun-rust-optimize-attribute.patch
# PATCH-FIX-OPENSUSE bun-rust-allocator-nightly.patch mpluskal@suse.com -- name std::alloc::AllocatorNightly for AstAlloc; the trait is there on the shipped compiler (core::alloc lacks it) and drain/splice/extract_if are bound on it (upstream nightly has it under core::alloc)
Patch6:         bun-rust-allocator-nightly.patch
# PATCH-FIX-OPENSUSE bun-rust-polonius-which.patch mpluskal@suse.com -- return the probe length from which()'s check helper instead of a reference borrowed across loop iterations; the shipped borrow checker (pre-Polonius) rejects that shape, upstream's nightly defaults to Polonius
Patch7:         bun-rust-polonius-which.patch
# PATCH-FIX-OPENSUSE bun-rust-polonius-entry.patch mpluskal@suse.com -- find the occupied slot index under a shared borrow and borrow it once after the probe loop; returning it from inside the loop needs Polonius
Patch8:         bun-rust-polonius-entry.patch
# PATCH-FIX-OPENSUSE bun-rust-polonius-diriter.patch mpluskal@suse.com -- next_parsed returns the dirent name offset/length instead of a reference into the refill buffer; next() reborrows it after the refill loop
Patch9:         bun-rust-polonius-diriter.patch
# PATCH-FIX-OPENSUSE bun-rust-lsquic-fnitem.patch mpluskal@suse.com -- pass a closure to map_or; an extern "C" fn item does not implement FnOnce on the shipped compiler
Patch10:        bun-rust-lsquic-fnitem.patch
# PATCH-FIX-OPENSUSE bun-rust-polonius-scope.patch mpluskal@suse.com -- grow Members Empty->Small->Inline->Table in a pre-pass loop that returns no borrow, then dispatch once; returning a slot reference from the grow loop needs Polonius
Patch11:        bun-rust-polonius-scope.patch
# PATCH-FIX-OPENSUSE bun-rust-arc-is-unique.patch mpluskal@suse.com -- declare arc_is_unique in bun_icu; Arc::is_unique is accepted bare on upstream's nightly but is unstable on the shipped compiler
Patch12:        bun-rust-arc-is-unique.patch
# PATCH-FIX-OPENSUSE bun-rust-uws-fnitem.patch mpluskal@suse.com -- pass closures to with_open_ssl; an extern "C" fn item does not implement FnOnce on the shipped compiler
Patch13:        bun-rust-uws-fnitem.patch
# PATCH-FIX-OPENSUSE bun-rust-test-runner-fnitem.patch mpluskal@suse.com -- pass closures to is_some_and/unwrap_or_else in the test runner; an extern "C" fn item does not implement FnOnce on the shipped compiler
Patch14:        bun-rust-test-runner-fnitem.patch
# PATCH-FIX-OPENSUSE bun-rust-crash-abort.patch mpluskal@suse.com -- call core::intrinsics::abort; abort_immediate does not exist on the shipped compiler
Patch15:        bun-rust-crash-abort.patch
# PATCH-FIX-OPENSUSE bun-rust-react-alloc-ext.patch mpluskal@suse.com -- declare allocator_ext; this crate uses allocator-extended slice iterators, which upstream's nightly accepts bare
Patch16:        bun-rust-react-alloc-ext.patch
# PATCH-FIX-OPENSUSE bun-rust-polonius-get-or-insert.patch mpluskal@suse.com -- probe before inserting at the three get-or-insert sites; returning the borrowed entry across the insert needs Polonius
Patch17:        bun-rust-polonius-get-or-insert.patch
BuildRequires:  cargo
# LLVM 23.1.x: upstream pins 23.1.1 (scripts/build/ci-images/spec.ts) and
# scripts/build/tools.ts accepts the same major.minor, so the distribution's
# 23.1.x needs no patch. It also requires clang's LLVM and rustc's LLVM to be
# the same major version - both are 23 here. (bun-llvm-22.patch is gone with
# 1.4.3: upstream moved 21 -> 23 and the distribution default moved 22 -> 23.)
BuildRequires:  clang23
BuildRequires:  cmake >= 3.24
BuildRequires:  gcc-c++
# Bun patches several of its vendored C dependencies with `git apply`.
BuildRequires:  git-core
BuildRequires:  lld23
BuildRequires:  llvm23
BuildRequires:  ninja
# The build driver runs on Node, and the build refuses anything below 25
# (scripts/build/configure.ts): the codegen scripts gate on import.meta.main,
# and upstream set the floor at the release after the one that added it rather
# than at 24.2. 26 is what upstream CI installs and what bun's own node headers
# dependency is pinned to, and Factory has no 25.
BuildRequires:  nodejs26
# WebKit cmake. This is not a Perl package: spec-cleaner --perl explodes
# this into hundreds of perl(...) module BRs and drops git-core.
BuildRequires:  perl
BuildRequires:  pkgconfig
BuildRequires:  python3
# Not an upstream floor, but 1.5.0 needs Rust 1.100: LLVM 23 for clang23,
# and the allocator_ext / type_info reflection APIs the workspace uses.
BuildRequires:  rust >= 1.100
# The build compiles the standard library from source in every profile
# (scripts/build/rust.ts), which needs the rust-src component.
BuildRequires:  rust-src
BuildRequires:  unzip
BuildRequires:  zstd
# Bun.secrets dlopens libsecret at run time, so no ELF dependency is generated
# for it. Without it that API fails with "libsecret not available"; everything
# else works, hence Recommends rather than Requires.
Recommends:     libsecret-1-0
# Everything listed ends up in the static binary; the libraries upstream replaced
# with Rust ports in 1.5.0 are derived code now and are no longer listed here.
Provides:       bundled(bcrypt) = 0.19.0
Provides:       bundled(boringssl)
Provides:       bundled(highway)
Provides:       bundled(lol-html)
Provides:       bundled(ls-qpack)
Provides:       bundled(lsquic)
Provides:       bundled(rust-argon2)
# bun:sqlite and node:sqlite are built against the SQLite amalgamation in
# Bun's own tree. Unbundling is not possible even in principle: the alternative
# Bun offers (LAZY_LOAD_SQLITE) is a macOS-only path that dlopens a hardcoded
# "libsqlite3.dylib" (src/jsc/bindings/sqlite/lazy_sqlite3.h), so on Linux
# there is no configuration that links or loads the system library.
Provides:       bundled(sqlite3) = %{bundled_sqlite}
Provides:       bundled(tinycc)
Provides:       bundled(usockets)
Provides:       bundled(uwebsockets)
Provides:       bundled(webkit)
# Upstream supports linux-x64 and linux-arm64 only.
ExclusiveArch:  x86_64 aarch64
%if %{with webkit_source}
# JavaScriptCore's own build system.
BuildRequires:  ruby
BuildRequires:  pkgconfig(icu-i18n)
BuildRequires:  pkgconfig(icu-uc)
%endif
%if %{without bootstrap}
BuildRequires:  bun >= 1.4.0
%endif

%description
Bun is an all-in-one JavaScript runtime and toolkit with a bundler, test
runner, and Node.js-compatible package manager.

%prep
%autosetup -p1 -n %{name}-bun-v%{version}

# JavaScriptCore. Bun's build expects a manual checkout here.
mkdir -p vendor/WebKit
tar --zstd -xf %{SOURCE1} -C vendor/WebKit --strip-components=1

# The dependency downloads, and the Rust crates and npm packages that are not
# part of that cache.
mkdir -p prefetch
tar --zstd -xf %{SOURCE2} -C prefetch
tar --zstd -xf %{SOURCE3}
tar --zstd -xf %{SOURCE4}

# The build runs node_modules/.bin/esbuild (scripts/build/configure.ts), and
# bun links that name straight at the prebuilt binary for the architecture the
# install ran on, so it is the one thing in that archive that cannot serve both
# architectures. Point it at esbuild's own launcher instead - the node script
# npm links here, which picks the platform package at run time. The archive
# carries that package for every architecture this builds for; everything else
# in it already chooses at run time.
find . -path '*/node_modules/.bin/esbuild' -exec ln -sf ../esbuild/bin/esbuild {} \;

# lol-html and rust-argon2 are both downloads and Rust path dependencies of
# the workspace, so they have to be unpacked before cargo can read the
# manifest. rust-argon2 was a crates.io dep in the snapshot; 1.4.0 vendors
# it to apply patches/rust-argon2/legacy-low-memory.patch (Bun.password
# still verifies argon2 hashes with memoryCost below 8).
mkdir -p vendor/lolhtml vendor/rust-argon2
tar -xzf "prefetch/by-url/$(grep -F 'oven-sh/lol-html' prefetch/manifest.sha256 | cut -d' ' -f1)" \
    -C vendor/lolhtml --strip-components=1
tar -xzf "prefetch/by-url/$(grep -F 'sru-systems/rust-argon2' prefetch/manifest.sha256 | cut -d' ' -f1)" \
    -C vendor/rust-argon2 --strip-components=1
patch -p1 -d vendor/rust-argon2 < patches/rust-argon2/legacy-low-memory.patch

%if %{with bootstrap}
mkdir -p bootstrap
%ifarch x86_64
unzip -q %{SOURCE100} -d bootstrap
%endif
%ifarch aarch64
unzip -q %{SOURCE101} -d bootstrap
%endif
mv bootstrap/bun-linux-*/bun bootstrap/bun
chmod +x bootstrap/bun
%endif

# Point cargo at the vendored crates. This has to go in CARGO_HOME rather than
# .cargo/config.toml, which Bun's build regenerates on every configure.
mkdir -p .cargo-home
cat >.cargo-home/config.toml <<EOF
[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "$PWD/cargo-vendor"
EOF

%if %{without rust_nightly}
# Bun pins a Rust nightly. Use the distribution compiler instead and open the
# unstable-feature gate, as rustc's own bootstrap does. Keep a placeholder:
# the build tracks the file as a ninja input, so deleting it breaks the build.
echo '# distro build uses system rust' > rust-toolchain.toml
%endif

%build
# Bun resolves its own toolchain (scripts/build/tools.ts) and never reads CC,
# CXX, AR or RANLIB - those are for the cc crate in the Rust workspace. Its
# resolver looks up "clang" with a version check, so an unversioned clang of a
# different major is rejected and clang-23 is found instead; but it looks up
# "clang++" with checkVersion:false ("clang++ is the same binary from the same
# install", which does not hold here) and takes the first hit in PATH.
# /usr/bin/clang++ is whatever major the unversioned clang package currently
# points at, so every C++ unit - JavaScriptCore and Bun's own bindings alike -
# can end up built by a different compiler than the C units. Put the right one
# first in PATH; the resolver tries each name across all of PATH before moving
# to the next name variant, so this wins. It is needed even while 23 is the
# distribution default, because that default moves on its own.
mkdir -p _clangshim
ln -sf %{_bindir}/clang-23 _clangshim/clang
ln -sf %{_bindir}/clang++-23 _clangshim/clang++
export PATH="$PWD/_clangshim:$PATH"
# llvm-ar, llvm-ranlib, llvm-nm and llvm-strip are looked up unversioned too,
# but openSUSE ships no unversioned names for those, so they already resolve to
# the 23 variants. ld.lld is version-checked like clang.
export CC=clang-23
export CXX=clang++-23
export AR=llvm-ar-23
export RANLIB=llvm-ranlib-23
export GIT_SHA="%{git_commit}"
export CARGO_HOME="$PWD/.cargo-home"
export CARGO_NET_OFFLINE=true
%if %{without rust_nightly}
export RUSTC_BOOTSTRAP=1
%endif
# Serve every dependency download from the prepared cache.
export BUN_BUILD_PREFETCH_DIR="$PWD/prefetch"
export BUN_WEBKIT_PATH="$PWD/vendor/WebKit"
%if %{with bootstrap}
export PATH="$PWD/bootstrap:$PATH"
%endif

# The build driver itself runs on Node - upstream's own CI invokes it this way
# (.buildkite/ci.mjs) - so the Bun above is reached only by the code
# generators that genuinely need it.
#
# --canary=off  otherwise the version is reported as a canary build.
# --lto=off     cross-language LTO needs rustc's own LLVM tools, which the
#               distribution compiler does not ship; it is off by default
#               outside upstream CI anyway.
# --baseline    on x86_64 this targets Nehalem, matching the openSUSE
#               x86-64-v2 baseline; the default needs AVX2. Not passed on
#               aarch64, which has a single target.
build_args=(--profile=release
            --build-dir=build/release
            --cache-dir="$PWD/build/cache"
            --canary=off
            --lto=off)
%if %{with webkit_source}
build_args+=(--webkit=local)
%endif
%ifarch x86_64
build_args+=(--baseline=on)
%endif

node --experimental-strip-types --no-warnings scripts/build.ts "${build_args[@]}"

%install
# bun-profile, not bun: a release build links bun-profile and then strips it
# into bun with --strip-all --strip-debug. Installing the stripped one leaves
# rpm nothing to extract, so no debuginfo package is built and the result is
# still flagged unstripped. bun-profile is the same binary before that step.
install -D -m 0755 build/release/bun-profile %{buildroot}%{_bindir}/bun
# Bun dispatches on argv[0]: invoked as bunx it runs `bun x`, the package
# runner (src/runtime/cli/mod.rs). Upstream's installer makes the same link.
ln -s bun %{buildroot}%{_bindir}/bunx

%check
%{buildroot}%{_bindir}/bun --version
# Anchored on the release form. A canary reports <ver>-canary.<stamp>+<sha>,
# which a bare substring match for the short sha would have accepted.
%{buildroot}%{_bindir}/bun --revision | grep -E "^%{version}\+%{git_short}"
%{buildroot}%{_bindir}/bun -e 'if (6 * 7 !== 42) process.exit(1)'
# The bundler and the package manager are the reason this package exists.
%{buildroot}%{_bindir}/bun build --help >/dev/null
%{buildroot}%{_bindir}/bun install --help >/dev/null

# The native surfaces this package makes bundled() claims about. --help exiting
# 0 proves nothing about any of them, and all three are statically linked, so
# nothing else in the build would notice if they broke.
#
# bun:sqlite, against the version the Provides advertises.
%{buildroot}%{_bindir}/bun -e 'import{Database}from"bun:sqlite";const v=new Database(":memory:").query("select sqlite_version() v").get().v;if(v!=="%{bundled_sqlite}")throw new Error("bundled(sqlite3) says %{bundled_sqlite}, runtime says "+v)'
# bun:ffi, dlopening a library built here rather than a system one, so the test
# fails on a broken FFI rather than on a missing dependency.
cat > _ffi_check.c <<'EOF'
long long ffi_smoke(long long a, long long b) { return a * b + 1; }
EOF
gcc -shared -fPIC -o _ffi_check.so _ffi_check.c
%{buildroot}%{_bindir}/bun -e 'import{dlopen,FFIType}from"bun:ffi";const{symbols:{ffi_smoke:f}}=dlopen("./_ffi_check.so",{ffi_smoke:{args:[FFIType.i64,FFIType.i64],returns:FFIType.i64}});const r=f(6n,7n);if(r!==43n)throw new Error("bun:ffi returned "+r)'
# bundled(tinycc): cc() compiles at run time with the vendored tcc. No #include,
# so this does not depend on the buildroot's libc headers.
cat > _tcc_check.c <<'EOF'
int tcc_smoke(int x) { return x * 2 + 2; }
EOF
%{buildroot}%{_bindir}/bun -e 'import{cc}from"bun:ffi";const{symbols:{tcc_smoke:g}}=cc({source:"./_tcc_check.c",symbols:{tcc_smoke:{args:["int"],returns:"int"}}});const r=g(20);if(r!==42)throw new Error("bundled(tinycc) returned "+r)'

# The compression and image codecs are Rust ports in Bun's own tree since
# 1.5.0; exercise them through the binary so a broken port fails here.
%{buildroot}%{_bindir}/bun -e 'const c=Bun.zstdCompressSync(Buffer.from("z".repeat(4096)));if(Bun.zstdDecompressSync(c).length!==4096)throw new Error("zstd round trip failed")'
%{buildroot}%{_bindir}/bun -e 'const z=require("node:zlib");const c=z.brotliCompressSync(Buffer.from("b".repeat(4096)));if(z.brotliDecompressSync(c).length!==4096)throw new Error("brotli round trip failed")'
# Bun.gzipSync/deflateSync go through the derived deflate port.
%{buildroot}%{_bindir}/bun -e 'const b=Buffer.from("d".repeat(4096));for(const[c,d]of[[Bun.gzipSync,Bun.gunzipSync],[Bun.deflateSync,Bun.inflateSync]])if(d(c(b)).length!==4096)throw new Error("libdeflate round trip failed")'
# The three image codecs, chained so that one seed exercises all of them:
# the derived PNG/JPEG/WebP codecs encode and decode in turn. A layout or
# constant mismatch in a port shows up here as a wrong size or a decode
# failure rather than at link time.
cat > _img_check.mjs <<'EOF'
const seed = Buffer.from(
  "iVBORw0KGgoAAAANSUhEUgAAAAgAAAAICAYAAADED76LAAAAXklEQVR42hXKMQHAMAgAsEqp" +
  "FKQgBSlIQQpOtvTIl3NOfZcgKZphOecKBEnRDHtfCIEgKZph44UUCJKiGTZfKIEgKZph64UW" +
  "CJKiGbZfGIEgKZph54UVCJKiGXbr+wH6kZfBPhkbiwAAAABJRU5ErkJggg==", "base64");
let bytes = seed;
for (const fmt of ["jpeg", "webp", "png"]) {
  bytes = await new Bun.Image(bytes)[fmt]().bytes();
  const m = await new Bun.Image(bytes).metadata();
  if (m.width !== 8 || m.height !== 8) {
    throw new Error(`${fmt}: got ${m.width}x${m.height}, expected 8x8`);
  }
  if (m.format !== fmt) throw new Error(`${fmt}: sniffed as ${m.format}`);
}
EOF
%{buildroot}%{_bindir}/bun run _img_check.mjs

%files
%license LICENSE.md
%doc README.md
%{_bindir}/bun
%{_bindir}/bunx

%changelog
