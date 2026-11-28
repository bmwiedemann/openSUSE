#
# spec file for package python-pplpy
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


Name:           python-pplpy
Version:        0.9.0
Release:        0
Summary:        Python PPL wrapper
License:        GPL-3.0-or-later
URL:            https://github.com/sagemath/pplpy
Source:         https://files.pythonhosted.org/packages/source/p/pplpy/pplpy-%{version}.tar.gz
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module cysignals}
BuildRequires:  %{python_module cysignals-devel}
BuildRequires:  %{python_module Cython}
BuildRequires:  %{python_module gmpy2 >= 2.2.0}
BuildRequires:  %{python_module meson-python >= 0.15}
BuildRequires:  %{python_module pip}
BuildRequires:  ppl-devel
BuildRequires:  fdupes
BuildRequires:  binutils
BuildRequires:  findutils
BuildRequires:  %{python_module pytest}
Requires:       python-cysignals
Requires:       python-gmpy2 >= 2.2.0
Suggests:       python-sphinx
%python_subpackages

%description
This Python package provides a wrapper to the C++ `Parma Polyhedra Library
(PPL) <http://bugseng.com/products/ppl/>`_.

The whole package started as a fork of a tiny part of the `Sage
<http://sagemath.org>`_ software.

How it works
------------

The names of objects and methods are the same as in the library:

.. code:: python

    >>> import ppl
    >>> x = ppl.Variable(0)
    >>> y = ppl.Variable(1)
    >>> z = ppl.Variable(2)
    >>> cs = ppl.Constraint_System()
    >>> cs.insert(x >= 0)
    >>> cs.insert(y >= 0)
    >>> cs.insert(z >= 0)
    >>> cs.insert(x + y + z == 1)
    >>> poly = ppl.C_Polyhedron(cs)
    >>> poly.minimized_generators()
    Generator_System {point(1/1, 0/1, 0/1), point(0/1, 1/1, 0/1), point(0/1, 0/1, 1/1)}

The available objects and functions from the `ppl` Python module are:

- `Variable`, `Variables_Set`, `Linear_Expression` (defined in `ppl.linear_algebra`)

- `MIP_Problem` (defined in `ppl.mip_problem`)

- `C_Polyhedron`, `NNC_Polyhedron` (defined in `ppl.polyhedron`)

- `Generator`, `Generator_System`, `Poly_Gen_Relation`, `point`,
  `closure_point`, `ray`, `line` (defined in `ppl.generator`)

- `Constraint`, `Constraint_System`, `Poly_Con_Relation`,
  `inequality`, `equation`, `strict_inequality` (defined in `ppl.constraint`)

%prep
%autosetup -p1 -n pplpy-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}
find %{buildroot} -name "*.so" | xargs strip

%check
%pytest_arch

%files %{python_files}
%doc CHANGES.txt README.rst
%license LICENSE.txt
%{python_sitearch}/ppl
%{python_sitearch}/pplpy-%{version}.dist-info

%changelog
