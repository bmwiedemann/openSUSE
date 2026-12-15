#
# spec file for package python-feedparser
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


%{?sle15_python_module_pythons}
Name:           python-feedparser
Version:        6.0.14
Release:        0
Summary:        Universal Feed Parser Module for Python
License:        BSD-2-Clause
URL:            https://github.com/kurtmckee/feedparser
Source:         https://files.pythonhosted.org/packages/source/f/feedparser/feedparser-%{version}.tar.gz
# PATCH-FIX-UPSTREAM inspired by https://github.com/kurtmckee/feedparser/issues/318 and the linked patches
Patch0:         chardet6.patch
# PATCH-FIX-OPENSUSE bsc#1292955 Fix XSS in HTML/SVG URI sanitization
Patch1:         CVE-2026-142694.patch
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module chardet}
BuildRequires:  %{python_module feedparser-sgmllib >= 2}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-feedparser-sgmllib >= 2
Recommends:     python-chardet
BuildArch:      noarch
%python_subpackages

%description
A universal feed parser module for Python that handles RSS 0.9x, RSS 1.0, RSS
2.0, CDF, Atom 0.3, Atom 1.0 feeds.

%prep
%autosetup -p1 -n feedparser-%{version}

# Make tests more verbose
sed -i -e 's/verbosity=1/verbosity=2/' tests/runtests.py

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%{python_expand export PYTHONPATH=%{buildroot}%{$python_sitelib}:${PWD}
$python tests/runtests.py
}

%files %{python_files}
%license LICENSE
%doc NEWS README.rst
%{python_sitelib}/feedparser/
%{python_sitelib}/feedparser-%{version}*-info

%changelog
