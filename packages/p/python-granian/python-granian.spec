#
# spec file for package python-granian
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


%bcond_without libalternatives
Name:           python-granian
Version:        2.8.10
Release:        0
Summary:        A Rust HTTP server for Python applications
# Granian is BSD-3-Clause; the rest comes from the crates of Cargo.lock, taking
# MIT or Apache-2.0 where a crate offers a choice, and from jemalloc
# (BSD-2-Clause)
License:        BSD-3-Clause AND MIT AND Apache-2.0 AND Apache-2.0 WITH LLVM-exception AND BSD-2-Clause AND 0BSD AND ISC AND Unicode-3.0
URL:            https://github.com/emmett-framework/granian
Source0:        https://files.pythonhosted.org/packages/source/g/granian/granian-%{version}.tar.gz
# Crates of Cargo.lock, made by the cargo_vendor service
Source1:        vendor.tar.zst
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module maturin >= 1.14.0 with %python-maturin < 2}
BuildRequires:  %{python_module pip}
BuildRequires:  alts
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       alts
Requires:       python-click >= 8.1.0
ExclusiveArch:  %{rust_tier1_arches}
# SECTION test requirements
BuildRequires:  %{python_module click >= 8.1.0}
BuildRequires:  %{python_module httpx}
BuildRequires:  %{python_module pytest-asyncio}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module sniffio}
BuildRequires:  %{python_module websockets}
# /SECTION
%python_subpackages

%description
Granian is a Rust HTTP server for Python applications built on top of
Hyper and Tokio.

%package dotenv
Summary:        Load environment files in Granian
Requires:       (python-python-dotenv >= 1.1 with python-python-dotenv < 2)
Requires:       python-granian = %{version}
BuildArch:      noarch

%description dotenv
The "dotenv" extra of Granian: loading environment files.

%package pname
Summary:        Customize the process names of Granian
Requires:       (python-setproctitle >= 1.3.3 with python-setproctitle < 1.4)
Requires:       python-granian = %{version}
BuildArch:      noarch

%description pname
The "pname" extra of Granian: customizing the processes' names.

%package reload
Summary:        Reload Granian on changes
Requires:       (python-watchfiles >= 1.0 with python-watchfiles < 2)
Requires:       python-granian = %{version}
BuildArch:      noarch

%description reload
The "reload" extra of Granian: reloading on file changes.

%package uvloop
Summary:        Run Granian on the uvloop event loop
Requires:       python-granian = %{version}
Requires:       python-uvloop >= 0.18.0
BuildArch:      noarch

%description uvloop
The "uvloop" extra of Granian: uvloop as the asyncio event loop.

%prep
%autosetup -p1 -n granian-%{version} -a1

%build
# The allocator upstream's Linux wheels and CI use
export MATURIN_PEP517_ARGS="--features jemalloc"
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/granian
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
# The tests import the module from the installed tree; fail early if the
# extension cannot be imported (-P: the source tree's granian/, without the
# extension, must not shadow it)
%python_expand PYTHONPATH=%{buildroot}%{$python_sitearch} PYTHONDONTWRITEBYTECODE=1 $python -P -c 'import granian._granian'
# As upstream's CI ("make test")
%pytest_arch -v tests

%post
%python_install_alternative granian

%postun
%python_uninstall_alternative granian

%files %{python_files}
%doc README.md
%license LICENSE
%python_alternative %{_bindir}/granian
%{python_sitearch}/granian
%{python_sitearch}/granian-%{version}.dist-info

%files %{python_files dotenv}

%files %{python_files pname}

%files %{python_files reload}

%files %{python_files uvloop}

%changelog
