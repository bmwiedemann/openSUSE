#
# spec file for package python-Django4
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


%define skip_python2 1
%define skip_python36 1
%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
# Selenium and memcached are not operational
%bcond_with selenium
%bcond_with memcached
%{?sle15_python_module_pythons}
Name:           python-Django4
# We want support LTS versions of Django -  numbered 2.2 -> 3.2 -> 4.2 etc
Version:        4.2.30
Release:        0
Summary:        A high-level Python Web framework
License:        BSD-3-Clause
URL:            https://www.djangoproject.com
Source:         https://www.djangoproject.com/m/releases/4.2/django-%{version}.tar.gz
Source1:        https://media.djangoproject.com/pgp/Django-%{version}.checksum.txt
Source2:        %{name}.keyring
Source99:       python-Django-rpmlintrc
# PATCH-FIX-UPSTREAM https://github.com/django/django/commit/da2f8e8257d1bea4215381684ca4abfcee333c43  Refs #34118 -- Improved sanitize_address() error message for tuple with empty strings.
Patch0:         sanitize_address.patch
# PATCH-FIX-OPENSUSE: ignore minor failure on Python 3.12
Patch1:         dirty-hack-remove-assert.patch
# PATCH-FIX-UPSTREAM https://github.com/django/django/commit/3426a5c33c36266af42128ee9eca4921e68ea876 Refs #34900 -- Fixed (...) test on Python 3.13+.
# sadly, it was not backported to 4.2.x branch
Patch2:         py313.patch
# PATCH-FIX-UPSTREAM https://github.com/django/django/pull/16459 fix tests afte r year 2038
Patch3:         fix2038.patch
# PATCH-FIX-UPSTREAM https://github.com/django/django/pull/19530 Fixed #36421 -- Made test_msgfmt_error_including_non_ascii compatible with with msgfmt 0.25.
Patch4:         support-msgfmt-0.25.patch
# PATCH-FIX-UPSTREAM https://github.com/django/django/pull/19639 Fixed #36499 -- Adjusted utils_tests.test_html.TestUtilsHtml.test_strip_tags following Python's HTMLParser new behavior.
# fixed and refined upstream, but some of our interpreters weren't updated to a new version yet and still only carry the patch, so providing the non-conditional version
Patch6:         test_strip_tags.patch
# PATCH-FIX-OPENSUSE skip-flaky-tests.patch skip tests which are erratic on OBS
Patch7:         skip-flaky-tests.patch
# three patches which together make Django4 compatible with Python 3.14
# PATCH-FIX-UPSTREAM https://github.com/django/django/commit/8d7b1423f89bcc3df57333fc79fa5aead17b0cbc Refs #35844 -- Fixed copying BaseContext and its subclasses on Python 3.14+.
# PATCH-FIX-UPSTREAM https://github.com/django/django/commit/34066d6cf3d66b8a3c7fac86912455dbb2ed0ed6 Refs #35844 -- Fixed tests for test --parallel option on Python 3.14+.
# PATCH-FIX-UPSTREAM https://github.com/django/django/commit/fcd9d08379a2aee3b2c49eab0d0b8db6fd66d091 Refs #35844 -- Fixed OtherModelFormTests.test_prefetch_related_queryset() test on Python 3.14+.
Patch8:         py314.patch
# PATCH-FIX-UPSTREAM CVE-2026-5766.patch bsc#1264153
Patch9:         CVE-2026-5766.patch
# PATCH-FIX-UPSTREAM CVE-2026-35192.patch bsc#1264154
Patch10:        CVE-2026-35192.patch
# PATCH-FIX-UPSTREAM CVE-2026-6907.patch bsc#1264152
Patch11:        CVE-2026-6907.patch
# PATCH-FIX-UPSTREAM CVE-2026-6873.patch bsc#1267578
Patch12:        CVE-2026-6873.patch
# PATCH-FIX-UPSTREAM CVE-2026-7666.patch bsc#1267579
Patch13:        CVE-2026-7666.patch
# PATCH-FIX-UPSTREAM CVE-2026-8404.patch bsc#1267580
Patch14:        CVE-2026-8404.patch
# PATCH-FIX-UPSTREAM CVE-2026-35193.patch bsc#1267576
Patch15:        CVE-2026-35193.patch
# PATCH-FIX-UPSTREAM CVE-2026-48587.patch bsc#1267577
Patch16:        CVE-2026-48587.patch
# PATCH-FIX-UPSTREAM CVE-2026-48588.patch bsc#1271029
Patch17:        CVE-2026-48588.patch
# PATCH-FIX-UPSTREAM CVE-2026-48588.patch bsc#1271030
Patch18:        CVE-2026-53877.patch
# PATCH-FIX-UPSTREAM CVE-2026-15307.patch bsc#1272997
Patch19:        CVE-2026-15307.patch
# PATCH-FIX-UPSTREAM CVE-2026-15337.patch bsc#1272998
Patch20:        CVE-2026-15337.patch
# PATCH-FIX-UPSTREAM CVE-2026-15830.patch bsc#1272999
Patch21:        CVE-2026-15830.patch
# PATCH-FIX-UPSTREAM CVE-2026-15920.patch bsc#1273000
Patch22:        CVE-2026-15920.patch
# PATCH-FIX-UPSTREAM CVE-2026-77050.patch bsc#1284481
# combined with bits of https://github.com/django/django/commit/0e94f292cda632153f2b3d9a9037eb0141ae9c2e
Patch23:        CVE-2026-77050.patch
# PATCH-FIX-UPSTREAM CVE-2026-84429.patch bsc#1284476
Patch24:        CVE-2026-84429.patch
# PATCH-FIX-UPSTREAM CVE-2026-87890.patch bsc#1284472
Patch25:        CVE-2026-87890.patch
# PATCH-FIX-UPSTREAM CVE-2026-87975.patch bsc#1284471
Patch26:        CVE-2026-87975.patch
# PATCH-FIX-UPSTREAM CVE-2026-108147.patch bsc#1289340
Patch27:        CVE-2026-108147.patch
# PATCH-FIX-UPSTREAM CVE-2026-111211.patch bsc#1289344
Patch28:        CVE-2026-111211.patch
# PATCH-FIX-UPSTREAM CVE-2026-111362.patch bsc#1289345
Patch29:        CVE-2026-111362.patch
# PATCH-FIX-UPSTREAM CVE-2026-113593.patch bsc#1289348
Patch30:        CVE-2026-113593.patch
# PATCH-FIX-UPSTREAM CVE-2026-114582.patch bsc#1289350
Patch31:        CVE-2026-114582.patch
# PATCH-FIX-UPSTREAM https://github.com/django/django/commit/33d2e5948a0bd365d1f41901bf7e44ec25ec6101 Fixed #37491 -- Reraised RecursionError as ValueError for deeply nested GeoJSON.
Patch32:        CVE-2026-111362-followup.patch
# PATCH-FIX-UPSTREAM CVE-2026-124827.patch bsc#1292901
Patch33:        CVE-2026-124827.patch
# PATCH-FIX-UPSTREAM CVE-2026-132092.patch bsc#1292899
Patch34:        CVE-2026-132092.patch
# PATCH-FIX-UPSTREAM CVE-2026-125673.patch bsc#1292898
Patch35:        CVE-2026-125673.patch
# PATCH-FIX-UPSTREAM CVE-2026-119642.patch bsc#1292896
Patch36:        CVE-2026-119642.patch
# PATCH-FIX-UPSTREAM CVE-2026-127929.patch bsc#1292900
Patch37:        CVE-2026-127929.patch
# PATCH-FIX-UPSTREAM CVE-2026-132809.patch bsc#1292895
Patch38:        CVE-2026-132809.patch
BuildRequires:  %{python_module Jinja2 >= 2.9.2}
BuildRequires:  %{python_module Pillow >= 6.2.0}
BuildRequires:  %{python_module PyYAML}
BuildRequires:  %{python_module argon2-cffi >= 19.1.0}
BuildRequires:  %{python_module asgiref >= 3.6.0}
BuildRequires:  %{python_module base >= 3.8}
BuildRequires:  %{python_module bcrypt}
BuildRequires:  %{python_module docutils}
BuildRequires:  %{python_module geoip2}
BuildRequires:  %{python_module numpy}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytz}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module sqlparse >= 0.3.1}
BuildRequires:  %{python_module tblib >= 1.5.0}
BuildRequires:  %{python_module wheel}
BuildRequires:  %{pythons}
BuildRequires:  fdupes
BuildRequires:  gpg2
BuildRequires:  python-rpm-macros
Requires:       python
Requires:       python-Pillow >= 6.2.0
Requires:       python-argon2-cffi >= 19.1.0
Requires:       python-asgiref >= 3.6.0
Requires:       python-bcrypt
Requires:       python-pytz
Requires:       python-setuptools
Requires:       python-sqlparse >= 0.3.1
Recommends:     python-Jinja2 >= 2.9.2
Recommends:     python-PyYAML
Recommends:     python-geoip2
Recommends:     python-pylibmc
Recommends:     python-pymemcache
Provides:       python-Django = %{version}
Conflicts:      %{python_module Django > %{version}}
Provides:       python-django = %{version}
Obsoletes:      python-django < %{version}
Provides:       python-South = %{version}
Obsoletes:      python-South < %{version}
BuildArch:      noarch
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
%if %{with memcached}
BuildRequires:  %{python_module pylibmc}
BuildRequires:  %{python_module pymemcache}
%endif
%if %{with selenium}
# python-selenium is supported only on the Intel architecture.
# Additionally chromedriver is only available on x86_64.
%ifarch %{ix86} x86_64
BuildRequires:  %{python_module selenium}
BuildRequires:  chromedriver
BuildRequires:  xvfb-run
%endif
%endif
%python_subpackages

%description
Django is a high-level Python Web framework that encourages rapid development and clean, pragmatic design.

%prep
# The publisher doesn't sign the source tarball, but a signatures file
# containing multiple hashes.
gpg --import %{SOURCE2}
gpg --verify %{SOURCE1}
#
# Verify hashes in that file against source tarball.
echo "`grep -e '^[0-9a-f]\{32\}  django-%{version}.tar.gz' %{SOURCE1} | cut -c1-32`  %{SOURCE0}" | md5sum -c
echo "`grep -e '^[0-9a-f]\{40\}  django-%{version}.tar.gz' %{SOURCE1} | cut -c1-40`  %{SOURCE0}" | sha1sum -c
echo "`grep -e '^[0-9a-f]\{64\}  django-%{version}.tar.gz' %{SOURCE1} | cut -c1-64`  %{SOURCE0}" | sha256sum -c

%autosetup -p1 -n django-%{version}

%build
%pyproject_wheel

%install
%pyproject_install

%python_clone -a %{buildroot}%{_bindir}/django-admin

%{python_expand install -D -m 0644 extras/django_bash_completion %{buildroot}%%{_datadir}/bash-completion/completions/django_bash_completion-%{$python_bin_suffix}.sh
# Fix wrong-script-interpreter
sed -i "s|^#!%{_bindir}/env python$|#!%{_bindir}/$python|" \
  %{buildroot}%{$python_sitelib}/django/conf/project_template/manage.py-tpl
}
%{python_compileall}
%{python_expand #
%fdupes %{buildroot}%{$python_sitelib}/django/
%fdupes %{buildroot}%{$python_sitelib}/Django-%{version}-py*.egg-info/
}

%check
export LANG=en_US.UTF8
export PYTHONDONTWRITEBYTECODE=1
%if %{with selenium}
export PATH=%{_libdir}/chromium:$PATH
%python_expand PYTHONPATH=.:%{buildroot}%{$python_sitelib} xvfb-run $python tests/runtests.py -v 2 --selenium=chrome
%else
%python_expand PYTHONPATH=.:%{buildroot}%{$python_sitelib} $python tests/runtests.py -v 2
%endif

%pre
%python_libalternatives_reset_alternative django-admin

%post
%{python_install_alternative django-admin}

%postun
%{python_uninstall_alternative django-admin}

%files %{python_files}
%doc AUTHORS README.rst
%license LICENSE
%python_alternative %{_bindir}/django-admin
%{_datadir}/bash-completion/completions/django_bash_completion-%{python_bin_suffix}.sh
%{python_sitelib}/django
%{python_sitelib}/[Dd]jango-%{version}*-info

%changelog
