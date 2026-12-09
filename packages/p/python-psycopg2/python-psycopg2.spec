#
# spec file for package python-psycopg2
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


%{?sle15_python_module_pythons}
Name:           python-psycopg2
Version:        2.9.13
Release:        0
Summary:        Python-PostgreSQL Database Adapter
License:        LGPL-3.0-or-later AND (LGPL-3.0-or-later OR ZPL-2.0) AND LicenseRef-SUSE-GPL-2.0-with-openssl-exception
URL:            https://www.psycopg.org/
Source:         https://files.pythonhosted.org/packages/source/p/psycopg2/psycopg2-%{version}.tar.gz
BuildRequires:  %{python_module devel >= 3.10}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 70.1}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  postgresql-contrib
BuildRequires:  postgresql-server
BuildRequires:  python-rpm-macros
# newer postgresql packages pg_config in -server-devel
%if 0%{?sle_version} > 150100 || 0%{?suse_version} > 1500
BuildRequires:  postgresql-server-devel >= 15
%else
BuildRequires:  postgresql-devel >= 15
%endif
%if 0%{?suse_version} || 0%{?fedora_version} >= 24
Suggests:       postgresql-server
%endif
%python_subpackages

%description
psycopg2 is a PostgreSQL database adapter for the Python programming
language.

psycopg2 is different from the other database adapter because it was
designed for heavily multi-threaded applications that create and destroy
lots of cursors and make a conspicuous number of concurrent INSERTs or
UPDATEs. psycopg2 also provides asychronous operations and support
for coroutine libraries.

%prep
%autosetup -p1 -n psycopg2-%{version}

%build
export CFLAGS="%{optflags} -fno-strict-aliasing"
%pyproject_wheel

%install
%pyproject_install
%fdupes %{buildroot}/%{_mandir}  # Create symlinks for man pages
%python_expand %fdupes %{buildroot}%{$python_sitearch}

%check
# Private test server (UTF8: Leap builds in the C locale); the last two -c
# settings and the empty REPL_DSN enable the 2PC and replication tests.
export PGDATA="$PWD/pgdata"
export PGHOST="$PWD/pgsocket"
mkdir -p "$PGHOST"
initdb --encoding=UTF8
pg_ctl -o "-c listen_addresses='' -k $PGHOST -c max_prepared_transactions=10 -c wal_level=logical" start
createdb psycopg2_test
psql -d psycopg2_test -c "CREATE EXTENSION hstore"
export PSYCOPG2_TEST_REPL_DSN=
%pyunittest_arch
pg_ctl stop

%files %{python_files}
%license LICENSE
%doc AUTHORS NEWS README.rst
%{python_sitearch}/psycopg2/
%{python_sitearch}/psycopg2-%{version}.dist-info

%changelog
