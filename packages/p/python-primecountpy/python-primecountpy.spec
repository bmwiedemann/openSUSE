#
# spec file for package python-primecountpy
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


Name:           python-primecountpy
Version:        0.2.1
Release:        0
Summary:        Cython interface for C++ primecount library
License:        GPL-2.0-or-later
URL:            https://github.com/dimpase/primecountpy
Source:         https://files.pythonhosted.org/packages/source/p/primecountpy/primecountpy-%{version}.tar.gz
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module cysignals}
BuildRequires:  %{python_module cysignals-devel}
BuildRequires:  %{python_module Cython >= 3.0}
BuildRequires:  %{python_module meson-python >= 0.16.0}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest}
BuildRequires:  libprimecount-devel
BuildRequires:  fdupes
Requires:       python-cysignals
Suggests:       python-sphinx
Suggests:       python-myst_parser
%python_subpackages

%description
This is a Cython interface to the C++ library [primecount](https://github.com/kimwalisch/primecount).

>>> import primecountpy as primecount
>>> primecount.prime_pi(1000)

See also: https://primecountpy.readthedocs.io)


%prep
%autosetup -p1 -n primecountpy-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
%python_expand PYTHONPATH="%{buildroot}%{$python_sitearch}" python%{$python_bin_suffix} -c "import primecountpy as primecount; print(primecount.prime_pi(1000))"

%files %{python_files}
%doc AUTHORS README.md
%license LICENSE
%{python_sitearch}/primecountpy
%{python_sitearch}/primecountpy-%{version}.dist-info

%changelog
