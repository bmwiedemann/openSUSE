#
# spec file for package python-anonymizeip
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


Name:           python-anonymizeip
Version:        1.0.0
Release:        0
Summary:        Python library for anonymizing IP addresses
License:        MIT
URL:            https://github.com/samuelmeuli/anonymize-ip
# The PyPI sdist does not ship the tests
Source:         https://github.com/samuelmeuli/anonymize-ip/archive/refs/tags/v%{version}.tar.gz#/anonymize-ip-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
BuildArch:      noarch
%python_subpackages

%description
This is a simple Python library for anonymizing IP addresses. Both IPv4 and
IPv6 addresses are supported.

%prep
%autosetup -p1 -n anonymize-ip-%{version}
# LICENSE is executable in the upstream repository
chmod -x LICENSE

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%pyunittest -v tests/test*.py

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitelib}/anonymizeip
%{python_sitelib}/anonymizeip-%{version}.dist-info

%changelog
