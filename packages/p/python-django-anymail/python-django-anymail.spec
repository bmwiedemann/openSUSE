#
# spec file for package python-django-anymail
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


Name:           python-django-anymail
Version:        15.3
Release:        0
Summary:        Django email integration for transactional ESPs
License:        BSD-3-Clause
URL:            https://github.com/anymail/django-anymail
# The PyPI sdist does not ship the tests
Source:         https://github.com/anymail/django-anymail/archive/refs/tags/v%{version}.tar.gz#/django-anymail-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module Django >= 5.0}
BuildRequires:  %{python_module boto3 >= 1.43.6}
BuildRequires:  %{python_module cryptography}
BuildRequires:  %{python_module idna}
BuildRequires:  %{python_module requests >= 2.4.3}
BuildRequires:  %{python_module responses}
BuildRequires:  %{python_module urllib3 >= 1.25.0}
# /SECTION
Requires:       python-Django >= 5.0
Requires:       python-idna
Requires:       python-requests >= 2.4.3
Requires:       python-urllib3 >= 1.25.0
# Extras amazon-ses (boto3), postal and sendgrid (cryptography)
Suggests:       python-boto3 >= 1.43.6
Suggests:       python-cryptography
BuildArch:      noarch
%python_subpackages

%description
Anymail lets you send and receive email in Django using your choice
of transactional email service providers (ESPs). It extends the
standard django.core.mail with many common ESP-added features, providing
a consistent API that avoids locking your code to one specific ESP
(and making it easier to change ESPs later if needed).

%prep
%autosetup -p1 -n django-anymail-%{version}
# Upstream's force-include, meant for building from the sdist, also puts
# README.rst at the top of site-packages; the source tree has it anyway
sed -i '/^force-include = {"README.rst" = "README.rst"}$/d' pyproject.toml

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# These tests patch S3EncryptionClient, from amazon-s3-encryption-client-python
# (extra amazon-ses, inbound email from S3), which is not packaged: its 4.0.0
# requires cryptography < 49
rm tests/test_amazon_ses_inbound.py
# As upstream's CI: CONTINUOUS_INTEGRATION excludes the live tests, which need
# real ESP accounts. -P and PYTHONPATH: the installed module, not the source
# tree's, with the tests from the source tree
export CONTINUOUS_INTEGRATION=true
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib}:$PWD PYTHONDONTWRITEBYTECODE=1 $python -P runtests.py

%files %{python_files}
%doc CHANGELOG.rst README.rst
%license LICENSE
%{python_sitelib}/anymail
%{python_sitelib}/django_anymail-%{version}.dist-info

%changelog
