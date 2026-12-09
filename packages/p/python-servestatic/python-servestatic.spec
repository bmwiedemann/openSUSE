#
# spec file for package python-servestatic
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
Name:           python-servestatic
Version:        4.3.4
Release:        0
Summary:        Production-grade static file server for Python WSGI & ASGI
License:        MIT
URL:            https://github.com/Archmonger/ServeStatic
# The PyPI sdist does not ship the tests
Source:         https://github.com/Archmonger/ServeStatic/archive/refs/tags/%{version}.tar.gz#/servestatic-%{version}.tar.gz
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  alts
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module Brotli}
BuildRequires:  %{python_module Django}
BuildRequires:  %{python_module asgiref}
BuildRequires:  %{python_module httpx}
BuildRequires:  %{python_module pytest-timeout}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module rcssmin}
BuildRequires:  %{python_module rjsmin}
# /SECTION
Requires:       alts
Requires:       python-asgiref
Suggests:       python-Brotli
Suggests:       python-rcssmin
Suggests:       python-rjsmin
BuildArch:      noarch
%python_subpackages

%description
ServeStatic simplifies static file serving with minimal lines of
configuration. It enables you to create a self-contained unit without
requiring external services like Nginx or Amazon S3. This can simplify any
production deployment, but is especially useful for platforms like Heroku,
OpenShift, and other PaaS providers.

This project is designed to work seamlessly with CDNs to ensure high
performance for traffic-intensive sites. It can be run in "standalone" mode,
or alongside any preexisting ASGI/WSGI app. A command-line interface is
provided to perform common tasks such as multi-format compression, file-name
hashing, and manifest generation. Extra features and auto-configuration are
available for Django users.

%prep
%autosetup -p1 -n ServeStatic-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/servestatic
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
%pytest --timeout 15 tests

%post
%python_install_alternative servestatic

%postun
%python_uninstall_alternative servestatic

%files %{python_files}
%doc CHANGELOG.md README.md
%license LICENSE.md
%python_alternative %{_bindir}/servestatic
%{python_sitelib}/servestatic
%{python_sitelib}/servestatic-%{version}.dist-info

%changelog
