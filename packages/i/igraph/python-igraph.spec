#
# spec file for package python-igraph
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


Name:           python-igraph
Version:        1.0.0
Release:        0
Summary:        Python interface to the igraph library
License:        GPL-2.0-or-later
URL:            https://igraph.org/python/
Source0:        https://files.pythonhosted.org/packages/source/i/igraph/igraph-%{version}.tar.gz#/python-igraph-%{version}.tar.gz
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module base >= 3.8}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  %{python_module texttable}
BuildRequires:  libigraph-devel
BuildRequires:  pkgconfig
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  gcc-c++
Requires:       %{python_module texttable}
Requires(post): update-alternatives
Requires(postun): update-alternatives
%python_subpackages

%description
Python interface to the igraph high performance graph library,
primarily aimed at complex network research and analysis.

%package devel
Summary:        Development files for %{name}
Requires:       %{name} = %{version}
BuildArch:      noarch

%description devel
Development files and header files for the igraph Python interface.

%prep
%autosetup -p1 -n igraph-%{version}

%build
export IGRAPH_USE_PKG_CONFIG=1
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/igraph
%{python_expand %fdupes %{buildroot}%{$python_sitearch}}

%check
%{python_expand export PYTHONPATH=%{buildroot}%{$python_sitearch}
$python -m unittest
}

%pre
# If libalternatives is used: Removing old update-alternatives entries.
%python_libalternatives_reset_alternative igraph

%post
%python_install_alternative igraph

%postun
%python_uninstall_alternative igraph

%files %{python_files}
%license LICENSE
%doc CHANGELOG.md README.md
%python_alternative %{_bindir}/igraph
%{python_sitearch}/igraph
%{python_sitearch}/igraph-%{version}*.dist-info

%files %{python_files devel}
%{_includedir}/python%{python_bin_suffix}/igraph

%changelog
