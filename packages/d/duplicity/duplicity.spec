#
# spec file for package duplicity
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
%define _python python3
%define _python_sitearch %{?python3_sitearch}
%define _python3_version %{?python3_version}
%else
%define _python python311
%define _python_sitearch %{?python311_sitearch}
%define _python3_version %{?python311_version}
%endif
Name:           duplicity
Version:        3.2.2
Release:        0
Summary:        Encrypted bandwidth-efficient backup using the rsync algorithm
License:        GPL-3.0-or-later
URL:            https://duplicity.gitlab.io/
Source:         https://gitlab.com/%{name}/%{name}/-/archive/rel.%{version}/%{name}-rel.%{version}.tar.bz2
BuildRequires:  %{_python}-boto3
BuildRequires:  %{_python}-devel
BuildRequires:  %{_python}-fasteners
BuildRequires:  %{_python}-pexpect
BuildRequires:  %{_python}-pycodestyle
BuildRequires:  %{_python}-pytest
BuildRequires:  %{_python}-pytest-timeout
BuildRequires:  %{_python}-pytest-xdist
BuildRequires:  %{_python}-setuptools
BuildRequires:  %{_python}-setuptools-gettext
BuildRequires:  %{_python}-setuptools_scm
BuildRequires:  fdupes
BuildRequires:  gnupg
BuildRequires:  librsync-devel >= 0.9.6
BuildRequires:  python-rpm-macros
BuildRequires:  rdiff
BuildRequires:  xz
Requires:       %{_python}-fasteners
Requires:       %{_python}-gnupg
Requires:       %{_python}-lockfile
Requires:       %{_python}-pexpect
Requires:       %{_python}-ptyprocess
Recommends:     %{_python}-boto3
Recommends:     %{name}-lang
Recommends:     lftp

%description
Duplicity incrementally backs up files and directories by encrypting
tar-format volumes with GnuPG and uploading them to a remote (or local)
file server. In theory many remote backends are possible; right now
local, ssh/scp, ftp, rsync, HSI, WebDAV, and Amazon S3 backends are
written.

Because duplicity uses librsync, the incremental archives are space
efficient and only record the parts of files that have changed since
the last backup. Currently duplicity supports deleted files, full unix
permissions, directories, symbolic links, fifos, etc., but not hard
links.

%lang_package

%prep
%autosetup -p1 -n %{name}-rel.%{version}
sed -i -e 's|%{_bindir}/env python3|%{_bindir}/%{_python}|g' duplicity/__main__.py
# Leap 16 and older ship pytest 8.3, lower the upstream minimum for them.
%if 0%{?suse_version} < 1699
sed -i 's/^minversion = "9.0"$/minversion = "8.3"/' pyproject.toml
grep -q '^minversion = "8.3"$' pyproject.toml || { echo "pytest minversion not lowered"; exit 1; }
%endif

%build
%if 0%{?suse_version} > 1500
%python3_build
%else
%{python311_build}
%endif

%install
%if 0%{?suse_version} > 1500
%python3_install
%else
%python311_install
%endif
rm -rf %{buildroot}%{_datadir}/doc/duplicity
xz CHANGELOG.md
perl -n -i -e 'print unless m,(%{_bindir}|%{_mandir}|%{_datadir}/doc|%{_datadir}/locale|%{_python_sitearch}/testing),' files.lst
%find_lang %{name}
%fdupes %{buildroot}%{_python_sitearch}

# The suite is not run on ppc64le, matching Fedora. Upstream issue #820
# and gpg hangs affect the functional tests there; the observed failures
# were TestGPG::test_GPGWriteFile and the two asym-cycle backup/restore
# tests on Tumbleweed.
%ifnarch ppc64le
%check
# pylint and black are developer style checks that need extra tooling.
# test_exception_handling expects the error from results_since_last_call(),
# but command() now collects the finished worker and raises it immediately.
%{_python} -m pytest -k 'not test_pylint and not test_black' \
  --deselect testing/unit/test_backend_pool.py::TestBackendPool::test_exception_handling
%endif

%files
%license COPYING
%doc AUTHORS.md CHANGELOG.md.xz README.md README-LOG.md
%{_bindir}/duplicity
%{_python_sitearch}/duplicity
%{_python_sitearch}/duplicity-*-py%{_python3_version}.egg-info
%{_mandir}/man1/duplicity.1%{?ext_man}

%files lang -f %{name}.lang

%changelog
