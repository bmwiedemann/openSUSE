#
# spec file for package oh-my-pi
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


%global         binary_name omp
%global         omp_libdir %{_libdir}/%{name}
%ifarch x86_64
%global         omp_arch x64
%endif
%ifarch aarch64
%global         omp_arch arm64
%endif

Name:           oh-my-pi
Version:        19.4.8
Release:        0
Summary:        Coding agent with the IDE wired in
License:        MIT
URL:            https://github.com/can1357/oh-my-pi
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
Source2:        node-vendor.tar.zst
Source3:        node_vendor
Source4:        README.SUSE
Patch0:         0001-rust-stable-compatibility.patch
Patch1:         0002-bundle-runtime-externals.patch
Patch2:         0003-disable-system-self-update.patch
BuildRequires:  bun >= 1.4.4
BuildRequires:  cargo >= 1.100
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.100
BuildRequires:  zstd
BuildRequires:  pkgconfig(libzstd)
Requires:       bun >= 1.4.4
ExclusiveArch:  x86_64 aarch64

%description
The most capable agent surface that ships. Continuously tuned by real-world use — complete out of the box, open all the way down.

60+ providers · 31 built-in tools · 14 lsp ops · 28 dap ops · ~80k lines of Rust core.

%prep
%autosetup -p1
tar --zstd -xf %{SOURCE1}
cat > .cargo/config.toml <<'EOF'
[env]
CMAKE_GENERATOR = "Ninja"
PCRE2_SYS_STATIC = "1"

[source.crates-io]
replace-with = "vendored-sources"

[source.vendored-sources]
directory = "vendor"
EOF
tar --zstd -xf %{SOURCE2}
sha256sum -c node-vendor.sha256

%build
%{set_build_flags}
# Opus's C sources are linked into the N-API shared library and require PIC.
export CFLAGS="$CFLAGS -fno-lto -fPIC"
export CXXFLAGS="$CXXFLAGS -fno-lto -fPIC"
export CARGO_NET_OFFLINE=true
export CMAKE_GENERATOR=Ninja
export CMAKE_POLICY_VERSION_MINIMUM=3.5
export PCRE2_SYS_STATIC=1
export ZSTD_SYS_USE_PKG_CONFIG=1
# Vendored xutf requires unstable portable_simd and stmt_expr_attributes.
export RUSTC_BOOTSTRAP=1
# Fat LTO with codegen-units=1 OOMs OBS aarch64 workers (~12 GiB); match upstream profile.ci.
export CARGO_PROFILE_RELEASE_LTO=thin
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=16
export HOME="$(mktemp -d)"

cargo build --frozen --release --locked -p omp-natives -j %{_smp_build_ncpus}

install -Dm0755 target/release/libpi_natives.so \
    packages/natives/native/pi_natives.linux-%{omp_arch}.node
bun scripts/stamp-native-version.ts --no-sign \
    packages/natives/native/pi_natives.linux-%{omp_arch}.node

bun --cwd=packages/collab-web run gen:export-viewer
bun --cwd=packages/coding-agent run gen:bundle

%install
install -d %{buildroot}%{omp_libdir}/empty
install -d %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-coding-agent/dist
cp -a packages/coding-agent/dist/. %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-coding-agent/dist/
install -Dm0644 packages/coding-agent/package.json \
    %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-coding-agent/package.json

install -d %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-natives/native
install -Dm0644 packages/natives/package.json \
    %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-natives/package.json
cp -a packages/natives/native/*.js \
    %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-natives/native/
install -Dm0755 packages/natives/native/pi_natives.linux-%{omp_arch}.node \
    %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-natives/native/pi_natives.linux-%{omp_arch}.node

cat > %{buildroot}%{omp_libdir}/omp-preload.js <<'EOF'
const launchCwd = process.env.OMP_LAUNCH_CWD;
if (launchCwd) {
	delete process.env.OMP_LAUNCH_CWD;
	try {
		process.chdir(launchCwd);
	} catch {}
}
EOF
chmod 0644 %{buildroot}%{omp_libdir}/omp-preload.js

install -d %{buildroot}%{_bindir}
cat > %{buildroot}%{_bindir}/%{binary_name} <<'EOF'
#!/bin/sh
set -e
export OMP_LAUNCH_CWD="$PWD"
cd "%{omp_libdir}/empty"
exec %{_bindir}/bun --preload "%{omp_libdir}/omp-preload.js" "%{omp_libdir}/node_modules/@oh-my-pi/pi-coding-agent/dist/cli.js" "$@"
EOF
chmod 0755 %{buildroot}%{_bindir}/%{binary_name}

%check
export HOME="$(mktemp -d)"
%{_bindir}/bun %{buildroot}%{omp_libdir}/node_modules/@oh-my-pi/pi-coding-agent/dist/cli.js --version

%files
%license LICENSE
%license packages/coding-agent/THIRD-PARTY-NOTICES.txt
%license packages/natives/THIRD-PARTY-NOTICES.txt
%doc README.md
%{_bindir}/%{binary_name}
%{omp_libdir}

%changelog
