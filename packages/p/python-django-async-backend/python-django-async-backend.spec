#
# spec file for package python-django-async-backend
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


Name:           python-django-async-backend
Version:        6.1.5
Release:        0
Summary:        Async Django ORM and PostgreSQL database backend
# LICENSE is Apache-2.0 (the metadata says MIT); the generated ORM files in
# django_async_backend/db/models/ are derived from Django's source (BSD-3-Clause)
License:        Apache-2.0 AND BSD-3-Clause
URL:            https://github.com/django-async/django-async-backend
# The PyPI sdist does not ship the tests
Source:         https://github.com/django-async/django-async-backend/archive/refs/tags/v%{version}.tar.gz#/django-async-backend-%{version}.tar.gz
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module poetry-core >= 2.0.0}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION test requirements
BuildRequires:  %{python_module Django >= 6.1}
BuildRequires:  %{python_module libcst}
BuildRequires:  %{python_module psycopg >= 3}
BuildRequires:  %{python_module psycopg-pool >= 3}
BuildRequires:  postgresql-server
# /SECTION
Requires:       python-Django >= 6.1
Requires:       python-psycopg >= 3
Suggests:       python-psycopg-pool >= 3
BuildArch:      noarch
%python_subpackages

%description
Django's a-prefixed ORM methods (aget, acreate, …) are thin sync_to_async
wrappers: the query still runs on a threadpool, on a synchronous connection.
django-async-backend replaces the database layer itself, so queries are issued
on a real asyncio connection through psycopg 3, with async transactions, async
cursors and optional connection pooling — no thread emulation.

%prep
%autosetup -p1 -n django-async-backend-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# Upstream's CI runs "cd tests && python manage.py test" against a PostgreSQL
# server. Start one in the build directory, with the socket in /tmp: /run is
# not writable and a socket path under the build directory can exceed 107 bytes.
pgd=$PWD/postgresql
find /tmp -name '.s.PGSQL.*' -delete
initdb -D $pgd
pg_ctl start -D $pgd -l pg_log -w \
  -o '-c fsync=off -c synchronous_commit=off -c full_page_writes=off -c unix_socket_directories=/tmp' \
  || { cat pg_log; exit 1; }
trap 'pg_ctl stop -D $pgd -m immediate' EXIT
# tests/settings.py connects as "postgres" to host "localhost"
createuser -h /tmp -s postgres
sed -i 's|"HOST": "localhost"|"HOST": "/tmp"|' tests/settings.py
# the test expects the PostgreSQL major version of upstream's CI (15)
sed -i 's|assertEqual((await new_connection.get_database_version())\[0\], 15)|assertGreaterEqual((await new_connection.get_database_version())[0], 15)|' \
  tests/db/backends/postgresql/test_async_backend.py
# from tests/, the module in the source tree is not on the path: the installed
# one is tested
cd tests
# PYTHONDONTWRITEBYTECODE: as %%pytest does
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} PYTHONDONTWRITEBYTECODE=1 $python manage.py test -v 2

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitelib}/django_async_backend
%{python_sitelib}/django_async_backend-%{version}.dist-info

%changelog
