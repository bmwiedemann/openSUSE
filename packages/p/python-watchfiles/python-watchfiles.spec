#
# spec file for package python-watchfiles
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
%if "%{flavor}" == "test"
%define psuffix -test
%bcond_without test
%else
%define psuffix %{nil}
%bcond_with test
%endif
##################################

%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif

%{?sle15_python_module_pythons}
Name:           python-watchfiles%{psuffix}
Version:        1.3.0
Release:        0
Summary:        File watching and code reload in python
License:        MIT
URL:            https://github.com/samuelcolvin/watchfiles
Source0:        https://github.com/samuelcolvin/watchfiles/archive/refs/tags/v%{version}.tar.gz#/watchfiles-%{version}-gh.tar.gz
Source1:        vendor.tar.xz
# PATCH-FIX-UPSTREAM gh#samuelcolvin/watchfiles#384
Patch0:         support-pytest-9.1.patch
BuildRequires:  %{python_module anyio >= 3.0.0}
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module maturin >= 0.14.16}
BuildRequires:  %{python_module pip}
BuildRequires:  cargo-packaging
BuildRequires:  dos2unix
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-anyio >= 3.0.0
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif

# SECTION test requirements
%if %{with test}
BuildRequires:  %{python_module dirty-equals}
BuildRequires:  %{python_module pytest-mock}
BuildRequires:  %{python_module pytest-pretty}
BuildRequires:  %{python_module pytest-timeout}
BuildRequires:  %{python_module pytest}
# The test flavor requires the main package built by the primary run
BuildRequires:  %{python_module watchfiles = %{version}}
%endif
# /SECTION

%python_subpackages

%description
A package for file watching and code reload in python.

This package was previously named "watchgod".

%prep
%autosetup -p1 -n watchfiles-%{version} -a1
# Need to replace version because we build from github archive
sed -i 's/version = "0.0.0"/version = "%{version}"/' Cargo.toml

%build
# Only build the wheel if we are not in the test flavor
%if !%{with test}
%pyproject_wheel
%endif

%install
# Only install binaries and handle alternatives if we are not in the test flavor
%if !%{with test}
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/watchfiles
%python_expand %fdupes %{buildroot}%{$python_sitearch}
%endif

# Check block is only executed for the test flavor
%if %{with test}
%check
# Move source out of the way to ensure we test the installed package
mv watchfiles watchfiles.movedaway
%pytest_arch
%endif

%if !%{with test}
%post
%python_install_alternative watchfiles

%postun
%python_uninstall_alternative watchfiles

%pre
%python_libalternatives_reset_alternative watchfiles

%files %{python_files}
%license LICENSE
%doc README.md docs/*
%python_alternative %{_bindir}/watchfiles
%{python_sitearch}/watchfiles
%{python_sitearch}/watchfiles-%{version}.dist-info
%endif

%changelog
