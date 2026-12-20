#
# spec file for package switchyard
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


%define python_subpackage_only 1
Name:           switchyard
Version:        0.5.0
Release:        0
Summary:        Routing and translating proxy for LLM traffic
# Legal-Review-Notice: the shipped binaries statically link their Rust
# dependencies; License: is the union over the closures of the two targets.
#  - Targets: switchyard-server (the daemon) and switchyard-py (the pyo3
#    extension module) - not the whole vendor tree.
#  - Method: vendor.tar.zst extracted over the sources, then cargo tree
#    --offline -p <target> -e normal --prefix none per target triple.
#  - 278 crates in the server closure, 287 in the extension's (a strict
#    superset, unioned over aarch64+x86_64); each mapped to its Cargo.toml.
#  - No GPL/LGPL/AGPL/MPL/EPL/CDDL/CC-BY-SA/SSPL/OSL crate in either closure.
#  - Where offered, Apache-2.0 is elected (MIT where Apache-2.0 is not on
#    offer); dual-licensed crates collapse into Apache-2.0/MIT as follows.
#  - "MIT OR Apache-2.0" (137), "Apache-2.0 OR MIT" (14), "Apache-2.0 OR ISC
#    OR MIT" (3), "Unlicense OR MIT" (2), one BSL-1.0 and one BSD-2-Clause.
#  - Irreducible: MIT-only (67, incl. pythonize), Unicode-3.0 (20, incl.
#    unicode-ident), Unicode-DFS-2016 (unicode_names2), Zlib, MIT-0.
#  - ISC (aws-lc-rs, aws-lc-sys, rustls-webpki, untrusted), BSD-3-Clause
#    (subtle, matchit, aws-lc-sys): all on openSUSE's accepted list.
#  - The extension adds nine crates over the daemon (pyo3 family, pythonize,
#    target-lexicon, switchyard-py) and no new identifier.
#  - target-lexicon ("Apache-2.0 WITH LLVM-exception") is NOT declared: a
#    proc-macro helper, never linked into either shipped artifact.
#  - Workspace crates not built (soak, nemo-relay-plugin, examples) impose
#    nothing - see %%build's -p scoping.
License:        Apache-2.0 AND MIT AND BSD-3-Clause AND ISC AND MIT-0 AND Unicode-3.0 AND Unicode-DFS-2016 AND Zlib
URL:            https://github.com/NVIDIA-NeMo/Switchyard
Source0:        Switchyard-%{version}.tar.zst
Source1:        vendor.tar.zst
# Source-Binary-Exception: vendor.tar.zst:vendor/ring-*/pregenerated/*.o -- other-platform: Windows nasm objects ring links only for Windows x86 and x86_64
# Source-Binary-Exception: vendor.tar.zst:vendor/aws-lc-sys-*/builder/prebuilt-nasm/*.obj -- other-platform: Windows x86_64 objects for builds without nasm
# Source-Binary-Exception: vendor.tar.zst:vendor/windows_*/lib/* -- other-platform: Windows import libraries; no windows_* crate is compiled for a Linux target
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/src/rt/*.o -- other-platform: prebuilt wasm objects wit-bindgen links only into wasm targets
# Source-Binary-Exception: vendor.tar.zst:vendor/wit-bindgen-*/src/rt/*.a -- other-platform: prebuilt wasm archive wit-bindgen links only into wasm targets
# Source-Binary-Exception: vendor.tar.zst:vendor/napi-build-*/src/*.o -- other-platform: prebuilt wasm object napi links only for wasm targets
# Source-Binary-Exception: vendor.tar.zst:vendor/psm-*/src/arch/wasm32.o -- other-platform: wasm relocatable object psm links only into wasm32 targets
# wasi-cli@*.wasm is a module, so other-platform refuses it; stripped from
# vendor.tar.zst instead (nothing in the Linux closure uses it) - redo each re-vendor.
Source2:        %{name}.service
Source3:        system-user-%{name}.conf
BuildRequires:  %{python_module base >= 3.10}
# Upstream's declared PEP 517 backend is maturin (>=1.9,<2.0); it is what places
# the abi3 cdylib as switchyard_rust/_switchyard_rust, so it is not an
# optional convenience here.
BuildRequires:  %{python_module maturin >= 1.9}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module wheel}
BuildRequires:  ca-certificates-mozilla
BuildRequires:  cargo
BuildRequires:  cargo-packaging >= 1.2.0
# aws-lc-sys (pulled by rustls' aws-lc-rs backend) compiles its bundled AWS-LC
# C sources through cmake.
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  python-rpm-macros
# Cargo enforces the workspace's rust-version = "1.96.1", so declare the floor
# rather than letting OBS start a build that can only die in cargo.
BuildRequires:  rust >= 1.96.1
BuildRequires:  sysuser-tools
BuildRequires:  zstd
# The proxy speaks TLS to every upstream provider and reqwest's
# rustls-platform-verifier reads the system trust store, refusing to build a
# client when it is empty ("No CA certificates were loaded from the system").
Requires:       ca-certificates-mozilla
ExclusiveArch:  %{rust_tier1_arches}
%sysusers_requires
%{?systemd_ordering}
%{?python_enable_dependency_generator}
%python_subpackages

%description
Switchyard is a proxy and library for LLM traffic. It routes requests across
providers, translates between the OpenAI Chat, Anthropic Messages and OpenAI
Responses wire formats, and exports Prometheus metrics for requests, errors,
latency, tokens and routing overhead.

Routing algorithms are configured declaratively in TOML: pass-through, random
spread across several models for A/B benchmarking, LLM-as-classifier routing,
and signal-driven stage routing between a capable and an efficient target.

This package ships the standalone proxy as %{_bindir}/switchyard-server
together with a systemd service. The importable Python library is in
the python-switchyard subpackage.

%package -n python-%{name}
Summary:        Switchyard Python library
# Upstream declares no runtime requirements at all (dependencies = []),
# and the shipped modules import nothing beyond the standard library
# and the compiled extension, so nothing is declared by hand either.
# Upstream publishes this distribution to PyPI as nemo-switchyard while the
# import name is switchyard; provide the distribution name so it is findable.
Provides:       python-nemo-switchyard = %{version}-%{release}

%description -n python-%{name}
Switchyard routes LLM traffic across providers and translates between the
OpenAI Chat, Anthropic Messages and OpenAI Responses wire formats.

This package provides the importable switchyard and switchyard_rust
Python modules, including the compiled extension the library is built
on. The 0.3.0 upstream removed the former switchyard console script
and its serve/launch commands.

%prep
%autosetup -n Switchyard-%{version} -p1 -a1
# Upstream pins an exact toolchain and would make the build invoke rustup;
# drop it so the distribution cargo/rustc is used.
rm -f rust-toolchain.toml
# Upstream's .cargo/config.toml raises the ISA baseline to x86-64-v3 (AVX2,
# Haswell 2013+) and to neoverse-n1. Extracting vendor.tar.zst replaces that
# file with the [source.*]-only one obs-service-cargo generates, which is what
# the offline build needs - but the tuning must not come back by any route,
# because %%{cargo_build} neutralises config-file rustflags only as a side
# effect of exporting a non-empty RUSTFLAGS, and maturin gets no such
# protection. Distribution binaries must run on the openSUSE baseline, so strip
# any [target.*] table and then assert that no rustflags survive anywhere under
# .cargo/ (including a .cargo/config, which cargo would prefer over
# .cargo/config.toml and silently shadow it).
sed -i '/^\[target\./,/^$/d' .cargo/config.toml
if grep -rqE 'rustflags|target-cpu' .cargo/; then
    echo "ERROR: .cargo/ still carries rustflags that raise the ISA baseline" >&2
    exit 1
fi

%build
export CARGO_NET_OFFLINE=true
# switchyard-server is the only workspace binary this package ships; the other
# members are libraries or unshipped harnesses (soak, examples, relay plugin). crates/switchyard-py is built separately
# below, by maturin, because it is a pyo3 cdylib that has to land inside the
# Python package tree rather than in %%{_bindir}.
%cargo_build -- -p switchyard-server
# Record the crates actually linked into the two shipped artifacts for the
# attribution installed below (see the Legal-Review-Notice above).
{ cargo tree --offline -p switchyard-server -e normal --prefix none
  cargo tree --offline -p switchyard-py -e normal --prefix none
} | awk 'NF >= 2 { print $1 "-" substr($2, 2) }' | sort -u > linked-crates.txt
# maturin is not driven through %%__cargo, so the distribution's hardening flags
# and the DWARF that find-debuginfo.sh needs have to be handed to it explicitly;
# this is the exact expression %%__cargo uses. Keeping RUSTFLAGS non-empty is
# also the second line of defence behind %%prep's guard, since cargo consults
# config-file rustflags only when RUSTFLAGS is unset.
export RUSTFLAGS="%{?__rustflags} %{?build_rustflags}"
# The pyo3 extension is built abi3-py312, so one stable-ABI object serves every
# supported interpreter; each flavour still gets its own wheel so that pip
# writes the correct dist-info and console script per flavour.
%pyproject_wheel
%sysusers_generate_pre %{SOURCE3} %{name} system-user-%{name}.conf

%install
install -D -m 0755 target/release/switchyard-server %{buildroot}%{_bindir}/switchyard-server
install -D -m 0644 %{SOURCE2} %{buildroot}%{_unitdir}/%{name}.service
install -D -m 0644 %{SOURCE3} %{buildroot}%{_sysusersdir}/system-user-%{name}.conf
install -d -m 0755 %{buildroot}%{_sbindir}
ln -s service %{buildroot}%{_sbindir}/rc%{name}
# The daemon has no built-in configuration; the admin drops config.toml here.
install -d -m 0750 %{buildroot}%{_sysconfdir}/%{name}

%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}

# Apache-2.0 section 4(d) and the MIT/BSD/ISC notice clauses apply to the
# statically linked crates, so ship each one's own licence text. The tree is
# assembled once here and then copied into every package that ships a
# statically linked artifact, rather than listed as a relative %%license entry,
# because %%license copies happen after %%install and %%fdupes would then not
# see them: the ~350 files hold only ~130 distinct texts, and without the
# deduplication rpmlint scores a megabyte of files-duplicated-waste. Each copy
# is deduplicated on its own so that no symlink ever crosses a package
# boundary, which one shared %%fdupes run over %%{_defaultlicensedir} would do.
while read -r crate; do
    for f in "vendor/$crate"/LICENSE* "vendor/$crate"/LICENCE* \
             "vendor/$crate"/COPYING* "vendor/$crate"/NOTICE*; do
        [ -f "$f" ] || continue
        install -D -m 0644 "$f" "vendor-licenses/$crate/$(basename "$f")"
    done
done < linked-crates.txt
install -d %{buildroot}%{_defaultlicensedir}/%{name}
cp -a vendor-licenses %{buildroot}%{_defaultlicensedir}/%{name}/vendor
%fdupes -s %{buildroot}%{_defaultlicensedir}/%{name}
%python_expand install -d %{buildroot}%{_defaultlicensedir}/$python-%{name}
%python_expand cp -a vendor-licenses %{buildroot}%{_defaultlicensedir}/$python-%{name}/vendor
%python_expand %fdupes -s %{buildroot}%{_defaultlicensedir}/$python-%{name}

%check
# The whole Rust suite runs offline and nothing is excluded. The config tests do
# construct a reqwest client, and reqwest's rustls-platform-verifier reads the
# system trust store, so the build root needs one (BuildRequires:
# ca-certificates-mozilla) or they fail with "No CA certificates were loaded
# from the system". No test contacts the network: the integration tests bind
# 127.0.0.1:0 and the configured endpoints are example.test URLs.
%cargo_test -- -p switchyard-server
# Upstream's pytest suite needs unpackaged plugins (pytest-markdown-docs, respx)
# and a git-only harbor dependency, so the Python side is covered by a smoke
# test instead. It has to assert more than "import switchyard": import the
# libsy namespace too (it re-exports the compiled extension's classifiers),
# and require the version to match. Two mechanics matter here. Each
# %%python_expand argument must be ONE physical line: the macro re-emits its
# argument per flavour, and a backslash-continued argument gets truncated at
# the first newline for every flavour but the last - which fails as a shell
# syntax error, not as a test failure. And $python needs -P, or sys.path[0]
# would be the current directory - the unbuilt source tree - which shadows
# the installed package the test is supposed to exercise.
%python_expand PYTHONPATH=%{buildroot}%{$python_sitearch} $python -P -B -c "import os, switchyard, switchyard.libsy, switchyard_rust; d = os.path.dirname(switchyard.__file__); assert d.startswith('%{buildroot}'), d; assert switchyard.__version__ == '%{version}', switchyard.__version__; print('smoke ok:', switchyard.__version__)"

%pre -f %{name}.pre
%service_add_pre %{name}.service

%post
%service_add_post %{name}.service

%preun
%service_del_preun %{name}.service

%postun
%service_del_postun %{name}.service

%files
%license LICENSE NOTICE
%license %{_defaultlicensedir}/%{name}/vendor
# INSTALLATION.md is deliberately not shipped here: it documents installing the
# Python distribution, so it belongs with python-switchyard.
%doc README.md CHANGELOG.md SECURITY.md docs
%doc dev-server/config.toml
%dir %attr(0750,root,switchyard) %{_sysconfdir}/%{name}
%{_bindir}/switchyard-server
%{_sbindir}/rc%{name}
%{_unitdir}/%{name}.service
%{_sysusersdir}/system-user-%{name}.conf

%files %{python_files %{name}}
%license LICENSE NOTICE
%license %{_defaultlicensedir}/%{python_flavor}-%{name}/vendor
%doc README.md INSTALLATION.md
%{python_sitearch}/switchyard
%{python_sitearch}/switchyard_rust
%{python_sitearch}/nemo_switchyard-%{version}.dist-info

%changelog
