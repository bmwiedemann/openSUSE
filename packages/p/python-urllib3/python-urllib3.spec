#
# spec file for package python-urllib3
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


%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "test"
%define psuffix -test
%bcond_without test
%else
%define psuffix %{nil}
%bcond_with test
%endif
%{?sle15_python_module_pythons}
Name:           python-urllib3%{psuffix}
Version:        2.8.1
Release:        0
Summary:        HTTP library with thread-safe connection pooling, file post, and more
License:        MIT
URL:            https://urllib3.readthedocs.org/
Source:         https://files.pythonhosted.org/packages/source/u/urllib3/urllib3-%{version}.tar.gz
# https://github.com/urllib3/urllib3/issues/3334
%define hypercorn_commit d1719f8c1570cbd8e6a3719ffdb14a4d72880abb
Source1:        https://github.com/urllib3/hypercorn/archive/%{hypercorn_commit}/hypercorn-%{hypercorn_commit}.tar.gz
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module hatch-vcs}
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
#!BuildIgnore:  python-requests
Requires:       ca-certificates-mozilla
Recommends:     python-Brotli >= 1.2.0
Recommends:     python-PySocks >= 1.7.1
Recommends:     python-h2 >= 4
Recommends:     (python-backports.zstd >= 1.0.0 if python-base < 3.14)
BuildArch:      noarch
%if %{with test}
BuildRequires:  %{python_module Brotli >= 1.2.0}
BuildRequires:  %{python_module PySocks >= 1.7.1}
BuildRequires:  %{python_module Quart >= 0.20}
BuildRequires:  %{python_module backports.zstd >= 1.0.0 if %python-base < 3.14}
BuildRequires:  %{python_module cryptography >= 44.0.2}
BuildRequires:  %{python_module flaky}
BuildRequires:  %{python_module h2 >= 4.1}
BuildRequires:  %{python_module httpx >= 0.28.1}
BuildRequires:  %{python_module idna >= 3.10}
BuildRequires:  %{python_module psutil}
BuildRequires:  %{python_module pyOpenSSL >= 25.0}
BuildRequires:  %{python_module pytest >= 8.3.4}
BuildRequires:  %{python_module pytest-socket >= 0.7}
BuildRequires:  %{python_module pytest-timeout >= 2.3.1}
BuildRequires:  %{python_module pytest-xdist}
BuildRequires:  %{python_module quart-trio >= 0.12}
BuildRequires:  %{python_module trio >= 0.27}
BuildRequires:  %{python_module trustme >= 1.2.1}
BuildRequires:  %{python_module urllib3 >= %{version}}
BuildRequires:  timezone
%else
Conflicts:      python-urllib3 < 2
%endif
%python_subpackages

%description
Highlights

- Re-use the same socket connection for multiple requests
  (HTTPConnectionPool and HTTPSConnectionPool)
  (with optional client-side certificate verification).
- File posting (encode_multipart_formdata).
- Built-in redirection and retries (optional).
- Supports gzip and deflate decoding.
- Thread-safe and sanity-safe.
- Works with AppEngine, gevent, and eventlib.
- Supports Python 3.10+, 100% unit test coverage.
- Small and easy to understand codebase perfect for extending and building upon.
  For a more comprehensive solution, have a look at
  Requests which is also powered by urllib3.

%prep
%autosetup -p1 -n urllib3-%{version}
# https://github.com/urllib3/urllib3/issues/3334
%if %{with test}
mkdir ../patched-hypercorn
tar -C ../patched-hypercorn -zxf %{SOURCE1}
%endif

find . -type f -exec chmod a-x '{}' \;
find . -name __pycache__ -type d -exec rm -fr {} +

%build
%pyproject_wheel

%install
%if !%{with test}
%pyproject_install

%python_expand %fdupes %{buildroot}%{$python_sitelib}
%endif

%if %{with test}
%check
# https://github.com/urllib3/urllib3/issues/3334
export PYTHONPATH="$PWD/../patched-hypercorn/hypercorn-%{hypercorn_commit}/src"
# gh#urllib3/urllib3#2109
export CI="true"
# skip some randomly failing tests (mostly on i586, but sometimes they fail on other architectures)
skiplist="test_ssl_read_timeout or test_ssl_failed_fingerprint_verification or test_ssl_custom_validation_failure_terminates or test_close_after_handshake"
# gh#urllib3/urllib3#1752 and others: upstream's way of checking that the build
# system has a correct system time breaks (re-)building the package after too
# many months have passed since the last release.
skiplist+=" or test_recent_date"
# too slow to run in obs (checks 2GiB of data)
skiplist+=" or test_requesting_large_resources_via_ssl"
# Try to access external evil.com
skiplist+=" or test_deprecated_no_scheme"
# weird threading issues on OBS runners
skiplist+=" or test_http2_probe_blocked_per_thread"
# flaky test, works locally but fails in OBS with
# TypeError: _wrap_bio() argument 'incoming' must be _ssl.MemoryBIO, not _ssl.MemoryBIO
# deprecationwarnings in newer pycrypto:
skiplist+=" or test_verified_with_context or test_ssl_wrong_system_time or test_context_combines_with_ca_certs or test_ssl_correct_system_time"
skiplist+=" or test_https_proxy_forwarding_for_https or test_https_headers_forwarding_for_https"
# Leap 16.1 ships Python 3.13.13 with backported gh#python/cpython#146211 fix,
# causing upstream's version-gated xfail in test_connection.py to XPASS under xfail_strict=true.
%pytest -W ignore::DeprecationWarning -o xfail_strict=false %{?jobs:-n %jobs} -k "not (${skiplist})" --ignore test/with_dummyserver/test_socketlevel.py
%endif

%if ! %{with test}
%files %{python_files}
%license LICENSE.txt
%doc CHANGES.rst README.md
%{python_sitelib}/urllib3
%{python_sitelib}/urllib3-%{version}.dist-info
%endif

%changelog
