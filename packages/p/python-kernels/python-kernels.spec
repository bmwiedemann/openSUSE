#
# spec file for package python-kernels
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


%bcond_without libalternatives
Name:           python-kernels
Version:        0.19.3
Release:        0
Summary:        Downloadable compute kernels for Hugging Face Hub
# Legal-Review-Notice: upstream is Apache-2.0; the statically linked Rust
# extension adds MPL-2.0 from two crates, both shipped in registry.tar.zst.
# - colored, via hf-hub -> hf-xet -> xet-runtime;
# - option-ext, via xet-runtime -> shellexpand -> dirs -> dirs-sys.
License:        Apache-2.0 AND MPL-2.0
URL:            https://github.com/huggingface/kernels
Source0:        https://files.pythonhosted.org/packages/4c/c4/c9b67aa50f759ff892011f03b5fbf8f277b253fc206b79e212961783a57b/kernels-%{version}.tar.gz
# The PyPI sdist carries no license text; take it from the tagged upstream repo.
Source1:        https://raw.githubusercontent.com/huggingface/kernels/v%{version}/LICENSE
Source2:        registry.tar.zst
BuildRequires:  %{python_module PyYAML >= 6}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module huggingface-hub >= 1.32.0}
BuildRequires:  %{python_module maturin}
BuildRequires:  %{python_module packaging >= 20.0}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module tomli >= 2.0 if %python-base < 3.11}
BuildRequires:  %{python_module tomlkit >= 0.13.3}
BuildRequires:  %{python_module typing-extensions >= 4.0 if %python-base < 3.11}
BuildRequires:  alts
BuildRequires:  cargo-auditable
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  python-rpm-macros
BuildRequires:  zstd
Requires:       (python-tomli >= 2.0 if python-base < 3.11)
Requires:       (python-typing-extensions >= 4.0 if python-base < 3.11)
Requires:       alts
Requires:       python-PyYAML >= 6
Requires:       python-huggingface-hub >= 1.32.0
Requires:       python-packaging >= 20.0
Requires:       python-tomlkit >= 0.13.3
ExclusiveArch:  %{rust_tier1_arches} riscv64
%python_subpackages

%description
The Kernel Hub allows Python libraries and applications to load compute
kernels directly from the Hugging Face Hub. Such Hub kernels are made to be
portable, loadable in multiple versions side by side, and compatible across
Python versions, PyTorch build configurations and older C libraries.

The kernels Python package downloads, verifies and loads these kernels,
with a Rust core for fetching and locking versioned kernel artifacts.
It is the default compute-kernel backend of transformers >= 5.25.

%prep
%autosetup -p1 -n kernels-%{version}
# Source1 (upstream LICENSE, missing from the PyPI sdist) lands beside the
# extracted sources; %%license resolves it inside the source dir.
cp %{SOURCE1} .
rm -rfv .cargo
tar xf %{SOURCE2} -C $PWD

%build
# Embed cargo-auditable data so the bundled crates stay CVE-trackable.
mkdir -p %{_builddir}/auditable-shim
printf '#!/bin/sh\nexec %{_bindir}/cargo auditable "$@"\n' > %{_builddir}/auditable-shim/cargo
chmod +x %{_builddir}/auditable-shim/cargo
export PATH="%{_builddir}/auditable-shim:$PATH"
export CARGO_HOME=$PWD/.cargo
export CARGO_NET_OFFLINE=true
export CARGO_PROFILE_RELEASE_DEBUG=full
export CARGO_PROFILE_RELEASE_SPLIT_DEBUGINFO=off
export CARGO_PROFILE_RELEASE_STRIP=false
%pyproject_wheel

%install
export CARGO_NET_OFFLINE=true
export CARGO_PROFILE_RELEASE_DEBUG=full
export CARGO_PROFILE_RELEASE_SPLIT_DEBUGINFO=off
export CARGO_PROFILE_RELEASE_STRIP=false
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/kernels
%python_group_libalternatives kernels
# Recompile the installed modules as hash-based bytecode so .pyc invalidation
# does not depend on the reproducibility-clamped .py mtimes (otherwise trips
# python-bytecode-inconsistent-mtime).
%python_expand $python -m compileall -q -f --invalidation-mode=unchecked-hash -o 0 -o 1 -s %{buildroot} %{buildroot}%{$python_sitearch}/kernels
%python_expand %fdupes %{buildroot}/%{$python_sitearch}/*

%check
# The test suite needs torch plus network access to the Hugging Face Hub,
# so only an import smoke test of the built extension runs here.
export CARGO_HOME=$PWD/.cargo
%python_expand PYTHONPATH=%{buildroot}%{$python_sitearch} $python -B -c "import kernels; print(kernels.__version__)"

%pre
%python_libalternatives_reset_alternative kernels

%files %{python_files}
%license LICENSE
%doc README.md
%python_alternative %{_bindir}/kernels
%{python_sitearch}/kernels*

%changelog
