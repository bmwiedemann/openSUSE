#
# spec file for package python-mutmut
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


%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
%{?sle15_python_module_pythons}
Name:           python-mutmut
Version:        3.10.0
Release:        0
Summary:        Python mutation testing
License:        BSD-3-Clause
URL:            https://github.com/boxed/mutmut
Source:         https://github.com/boxed/mutmut/archive/%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module uv-build}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-click >= 8.4.2
Requires:       python-coverage >= 7.3.0
# Upstream wants libcst >= 1.9.0, not yet in the tree (has 1.8.6):
# 1.9.0 adds only Python 3.15 support and CodemodCommand import
# helpers, neither used here (libcst imports identical to 3.7.0).
Requires:       python-libcst >= 1.8.5
Requires:       python-pytest >= 6.2.5
Requires:       python-setproctitle >= 1.3.7
Requires:       python-textual >= 1.0.0
BuildArch:      noarch
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
# SECTION test requirements
BuildRequires:  %{python_module click >= 8.4.2}
BuildRequires:  %{python_module coverage >= 7.3.0}
BuildRequires:  %{python_module inline-snapshot}
BuildRequires:  %{python_module libcst >= 1.8.5}
BuildRequires:  %{python_module pytest >= 6.2.5}
BuildRequires:  %{python_module pytest-asyncio}
# Upstream dev wants pytest-xdist >= 3.8.0, but the packaged e2e
# test only needs "-n 2" (long available), so leave it unversioned
# for Leap 16.1 (has 3.6.1).
BuildRequires:  %{python_module pytest-xdist}
BuildRequires:  %{python_module setproctitle >= 1.3.7}
BuildRequires:  %{python_module textual >= 1.0.0}
# mutmut uses git as a soft dependency for change detection; without it the
# git-based cache-invalidation tests skip
BuildRequires:  git-core
# /SECTION
%python_subpackages

%description
Python mutation testing.

%prep
%autosetup -p1 -n mutmut-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/mutmut
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# the e2e type-checking tests shell out to the mypy and pyrefly type checkers
# (pyrefly is not packaged) and assert on version-specific snapshot output
# test_excluded_lines_reports_only_the_first_line_of_each_statement pins
# coverage.py analysis2 reporting only statement-start lines; the tree's
# coverage 7.14.3 reports full excluded statement lines instead (the "if
# that ever changes" case in the test's own comment). Harmless: the
# consumer unions the expansion (pragma_handling.expand_to_full_statements
# returns lines | expanded), so already-full input changes nothing, and
# the sibling honours-the-projects-coverage-config test still guards
# the feature end to end.
%pytest --ignore tests/e2e/test_e2e_type_checking.py --deselect tests/test_code_coverage.py::test_excluded_lines_reports_only_the_first_line_of_each_statement

%post
%python_install_alternative mutmut

%postun
%python_uninstall_alternative mutmut

%pre
%python_libalternatives_reset_alternative mutmut

%files %{python_files}
%doc README.rst
%license LICENSE
%python_alternative %{_bindir}/mutmut
%{python_sitelib}/mutmut
%{python_sitelib}/mutmut-%{version}.dist-info

%changelog
