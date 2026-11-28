#
# spec file for package python-ezdxf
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


%define packagename ezdxf
%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
Name:           python-ezdxf
Version:        1.4.5
Release:        0
Summary:        Python package for manipulating DXF drawings
License:        MIT
URL:            https://ezdxf.mozman.at/
Source:         https://github.com/mozman/ezdxf/archive/v%{version}.tar.gz#/%{packagename}-%{version}.tar.gz
# PATCH-FIX-UPSTREAM CVE-2026-137506 bsc#1292112 https://github.com/mozman/ezdxf/commit/8cde125a7370afb5988f73b978599172c05f53fd
Patch0:         CVE-2026-137506.patch
BuildRequires:  %{python_module fonttools}
BuildRequires:  %{python_module numpy}
BuildRequires:  %{python_module pyparsing >= 3.0.0}
BuildRequires:  %{python_module typing_extensions >= 4.6.0}
Requires:       python-fonttools
Requires:       python-numpy
Requires:       python-pyparsing >= 3.0.0
Requires:       python-typing_extensions >= 4.6.0
Recommends:     python-Pillow
Recommends:     python-PyMuPDF >= 1.20.0
Recommends:     python-matplotlib
Recommends:     python-qt5
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
# SECTION setup requirements
BuildRequires:  %{python_module Cython}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# /SECTION
# SECTION test requirements
BuildRequires:  %{python_module matplotlib}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module qt5}
# /SECTION
%python_subpackages

%description
A Python package to create and modify DXF drawings, independent from the
DXF version.

%prep
%autosetup -p1 -n %{packagename}-%{version}
sed -i '1 {/env python/ d}' src/ezdxf/addons/drawing/qtviewer.py

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/ezdxf
%{python_expand rm -v %{buildroot}%{$python_sitearch}/ezdxf/acc/*.[ch]
%fdupes %{buildroot}%{$python_sitearch}
}

%post
%python_install_alternative ezdxf

%postun
%python_uninstall_alternative ezdxf

%pre
%python_libalternatives_reset_alternative ezdxf

%check
# text2path: some tests only work with the presence of Arial font family
# test_distance_from_start: precision error on i586
%pytest_arch -k "not (test_814_text2path or test_distance_from_start)"

%files %{python_files}
%license LICENSE
%doc README.md
%python_alternative %{_bindir}/ezdxf
%{python_sitearch}/%{packagename}
%{python_sitearch}/%{packagename}-%{version}.dist-info

%changelog
