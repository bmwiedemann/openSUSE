#
# spec file for package python-imap_tools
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


Name:           python-imap_tools
Version:        1.16.0
Release:        0
Summary:        Work with email by IMAP
License:        Apache-2.0
URL:            https://github.com/ikvk/imap_tools
Source:         https://files.pythonhosted.org/packages/source/i/imap_tools/imap_tools-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.8}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Provides:       python-imap-tools = %{version}-%{release}
BuildArch:      noarch
%python_subpackages

%description
High level library for working with email by IMAP:

- Basic message operations: fetch, uids, numbers
- Parsed email message attributes
- Query builder for search criteria
- Actions with emails: copy, delete, flag, move, append
- Actions with folders: list, set, get, create, exists, rename,
  subscribe, delete, status
- IDLE commands: start, poll, stop, wait
- Exceptions on failed IMAP operations

%prep
%autosetup -p1 -n imap_tools-%{version}
sed -i 's/\r$//' README.rst

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# The other tests need live IMAP accounts and test data not shipped in the sdist
%pytest tests/test_query.py tests/test_utils.py tests/test_imap_utf7.py

%files %{python_files}
%license LICENSE
%doc README.rst
%{python_sitelib}/imap_tools
%{python_sitelib}/imap_tools-%{version}.dist-info

%changelog
