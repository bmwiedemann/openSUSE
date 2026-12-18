#
# spec file for package python-weasyprint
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


%global brotli_min_version     1.0.1
%global cffi_min_version       0.6
%global cssselect2_min_version 0.10.0
%global fonttools_min_version  4.59.2
%global tinyhtml5_min_version  2.0.0
%global Pillow_min_version     12.1.0
%global pypdf_min_version      0.11.0
%global Pyphen_min_version     0.9.1
%global tinycss2_min_version   1.5.0
%global zopfli_min_version     0.1.4

%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif

%{?sle15_python_module_pythons}
Name:           python-weasyprint
Version:        70.0
Release:        0
Summary:        Python module to convert web documents to PDF
License:        BSD-3-Clause
URL:            https://github.com/Kozea/WeasyPrint
Source:         https://files.pythonhosted.org/packages/source/w/weasyprint/weasyprint-%{version}.tar.gz
Source100:      python-weasyprint-rpmlintrc
# PATCH-FIX-UPSTREAM fix-pango-bindings.patch gh#Kozea/weasyprint/issues/3080
Patch0:         fix-pango-bindings.patch
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module flit-core}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
%if %{with libalternatives}
Requires:       alts
BuildRequires:  alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
Requires:       libgobject-2_0-0
Requires:       pango
Requires:       python-Pillow >= %{Pillow_min_version}
Requires:       python-Pyphen >= %{Pyphen_min_version}
Requires:       python-base >= 3.9
Requires:       python-cffi >= %{cffi_min_version}
Requires:       python-cssselect2 >= %{cssselect2_min_version}
Requires:       python-pydyf >= %{pypdf_min_version}
Requires:       python-tinycss2 >= %{tinycss2_min_version}
Requires:       python-tinyhtml5 >= %{tinyhtml5_min_version}
# SECTION fonttools[woff]
Requires:       python-FontTools >= %{fonttools_min_version}
Requires:       python-Brotli >= %{brotli_min_version}
Requires:       python-zopfli >= %{zopfli_min_version}
# /SECTION
BuildArch:      noarch
# SECTION test requirements
BuildRequires:  %{python_module FontTools >= %{fonttools_min_version}}
BuildRequires:  %{python_module Brotli >= %{brotli_min_version}}
BuildRequires:  %{python_module Pillow >= %{Pillow_min_version}}
BuildRequires:  %{python_module Pyphen >= %{Pyphen_min_version}}
BuildRequires:  %{python_module cffi   >= %{cffi_min_version}}
BuildRequires:  %{python_module cssselect2 >= %{cssselect2_min_version}}
BuildRequires:  %{python_module pydyf >= %{pypdf_min_version}}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module tinycss2 >= %{tinycss2_min_version}}
BuildRequires:  %{python_module tinyhtml5 >= %{tinyhtml5_min_version}}
BuildRequires:  %{python_module zopfli >= %{zopfli_min_version}}
BuildRequires:  dejavu-fonts
BuildRequires:  gs
BuildRequires:  harfbuzz-devel

BuildRequires:  libgobject-2_0-0
BuildRequires:  pango
BuildRequires:  xorg-x11-server
# /SECTION
Provides:       python-WeasyPrint = %{version}-%{release}
Obsoletes:      python-WeasyPrint < %{version}-%{release}
%python_subpackages

%description
WeasyPrint is a visual rendering engine for HTML and CSS that can
export to PDF. It aims to support web standards for printing.

It is based on various libraries but not on a full rendering engine
like WebKit or Gecko. The CSS layout engine is written in Python,
designed for pagination, and meant to be easy to hack on.

%prep
%autosetup -p1 -n weasyprint-%{version}
sed -i '/addopts/d' pyproject.toml

%build
export PYTHONPATH=$PWD
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}
%python_clone -a %{buildroot}%{_bindir}/weasyprint

%check
%pytest -k 'not test_emoji_text_svg'

%pre
# removing old update-alternatives entries
%python_libalternatives_reset_alternative weasyprint

%post
%python_install_alternative weasyprint

%postun
%python_uninstall_alternative weasyprint

%files %{python_files}
%doc README.rst
%license LICENSE
%python_alternative %{_bindir}/weasyprint
%{python_sitelib}/weasyprint
%{python_sitelib}/weasyprint-%{version}.dist-info

%changelog
