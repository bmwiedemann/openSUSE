#
# spec file for package python-minidump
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
Name:           python-minidump
Version:        0.0.24
Release:        0
Summary:        Python library to parse Windows minidump file format
License:        MIT
URL:            https://github.com/skelsec/minidump
Source:         https://files.pythonhosted.org/packages/source/m/minidump/minidump-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 61.0.0}
BuildRequires:  %{python_module wheel}
BuildRequires:  alts
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       alts
BuildArch:      noarch
%python_subpackages

%description
Python library to parse and read Microsoft minidump file format. Can create
minidumps on Windows machines using the windows API (implemented with
ctypes).

%prep
%autosetup -p1 -n minidump-%{version}
# library modules, not scripts: the console script is generated
find minidump -name '*.py' -exec sed -i '1{/^#!/d}' {} +

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/minidump
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# upstream provides no tests: import the modules that read minidump files
# (minidump.utils holds the Windows-only code that creates them)
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} $python -c 'import minidump.minidumpfile, minidump.aminidumpfile, minidump.minidumpshell'

%post
%python_install_alternative minidump

%postun
%python_uninstall_alternative minidump

%files %{python_files}
%doc README.md
%license LICENSE
%python_alternative %{_bindir}/minidump
%{python_sitelib}/minidump
%{python_sitelib}/minidump-%{version}.dist-info

%changelog
