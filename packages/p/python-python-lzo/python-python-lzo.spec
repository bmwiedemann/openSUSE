#
# spec file for package python-python-lzo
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
Name:           python-python-lzo
Version:        1.16
Release:        0
Summary:        Python bindings for the LZO data compression library
License:        GPL-2.0-only
URL:            https://github.com/jd-boyd/python-lzo
Source:         https://files.pythonhosted.org/packages/source/p/python_lzo/python_lzo-%{version}.tar.gz
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  dos2unix
BuildRequires:  fdupes
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  pkgconfig(lzo2)
%python_subpackages

%description
This module provides Python bindings for the LZO data compression library.

LZO is a lossless data compression library. Decompression requires no
memory. Different compression levels can be used to achieve better
ratios at the expense of time.

# i386 assembler objects in the sdist, never built; the extension uses lzo-2.10/src/*.c
# Source-Binary-Exception: python_lzo-1.16/lzo-2.10/asm/i386/obj/elf32/lzo1c_s1.o
# Source-Binary-Exception: python_lzo-1.16/lzo-2.10/asm/i386/obj/elf32/lzo1f_f1.o
# Source-Binary-Exception: python_lzo-1.16/lzo-2.10/asm/i386/obj/elf32/lzo1x_f1.o
# Source-Binary-Exception: python_lzo-1.16/lzo-2.10/asm/i386/obj/elf32/lzo1x_s1.o
# Source-Binary-Exception: python_lzo-1.16/lzo-2.10/asm/i386/obj/elf32/lzo1y_f1.o
# Source-Binary-Exception: python_lzo-1.16/lzo-2.10/asm/i386/obj/elf32/lzo1y_s1.o
%prep
%autosetup -n python_lzo-%{version}
dos2unix NEWS

%build
export PYTHON_LZO_SYSTEM_LZO=1
export CFLAGS="%{optflags}"
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
%pytest_arch tests

%files %{python_files}
%doc NEWS
%license COPYING
%{python_sitearch}/lzo.*so
%{python_sitearch}/python_lzo-%{version}.dist-info

%changelog
