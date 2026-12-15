#
# spec file for package re2c-tests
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

Name:           re2c-tests
Version:        4.6
Release:        0
Summary:        Upstream test suite for re2c
License:        Apache-2.0 AND LicenseRef-SUSE-Public-Domain AND CC0-1.0 AND PHP-3.01 AND Zend-2.0
URL:            https://github.com/skvadrik/re2c
Group:          Development/Tools/Building
Source0:        https://github.com/skvadrik/re2c/releases/download/%{version}/re2c-%{version}.tar.xz
Source10:       re2c-tests-run.sh
Source11:       re2c-tests-php-3.01.txt
Source12:       re2c-tests-zend-2.0.txt
Source13:       re2c-tests-apache-2.0.txt
Source14:       re2c-tests-cc0-1.0.txt
Source15:       re2c-tests.rpmlintrc
BuildArch:      noarch
# Pin the package to the re2c version the tests were taken from. A mismatched
# re2c makes the build fail, so the tests cannot silently drift from the tool.
BuildRequires:  re2c = %{version}
BuildRequires:  python3-base
Requires:       re2c = %{version}
Requires:       coreutils
Requires:       diffutils
Requires:       python3-base
Requires:       sed

%description
The upstream test suite for re2c, packaged on its own so it can be
installed and run against the installed re2c without changing the re2c
package or any of its subpackages.

The package version is the re2c version the tests were taken from, and it
requires exactly that re2c version. When re2c is updated, this package has
to be updated to the same version, otherwise it fails to build.

Run %{_libexecdir}/re2c-tests/run to execute the tests.

%prep
%autosetup -n re2c-%{version}

%build
# The build root must carry the re2c version these tests were taken from.
v=$(rpm -q --qf '%{VERSION}' re2c 2>/dev/null || true)
test "$v" = "%{version}" || { echo "re2c %{version} required, build root has ${v:-nothing}" >&2; exit 1; }

%install
for d in test examples include; do
  test -d "$d" || { echo "missing test data directory: $d" >&2; exit 1; }
done
install -d %{buildroot}%{_libexecdir}/re2c-tests/data
cp -a test examples include %{buildroot}%{_libexecdir}/re2c-tests/data/
# Drop the capture scaffolding and helper scripts run_tests.py does not use.
rm -rf %{buildroot}%{_libexecdir}/re2c-tests/data/test/captures/posix/.dat \
       %{buildroot}%{_libexecdir}/re2c-tests/data/test/captures/posix/.gen \
       %{buildroot}%{_libexecdir}/re2c-tests/data/test/captures/posix/.run
find %{buildroot}%{_libexecdir}/re2c-tests/data -name '*.sh' -delete
chmod 0644 %{buildroot}%{_libexecdir}/re2c-tests/data/test/encodings/gen_class_examples.hs
# Generate the upstream driver with installed paths.
for m in @PYTHON@ @top_srcdir@ @top_builddir@; do
  grep -q "$m" run_tests.py.in || { echo "missing $m in run_tests.py.in" >&2; exit 1; }
done
sed -e '1s|^#!.*|#!%{_bindir}/python3|' \
    -e 's|@top_srcdir@|%{_libexecdir}/re2c-tests/data|' \
    -e 's|@top_builddir@|%{_bindir}|' \
    run_tests.py.in > %{buildroot}%{_libexecdir}/re2c-tests/data/run_tests.py
chmod 0755 %{buildroot}%{_libexecdir}/re2c-tests/data/run_tests.py
install -m 0755 %{SOURCE10} %{buildroot}%{_libexecdir}/re2c-tests/run
cp %{SOURCE11} LICENSE.PHP-3.01
cp %{SOURCE12} LICENSE.Zend-2.0
cp %{SOURCE13} LICENSE.Apache-2.0
cp %{SOURCE14} LICENSE.CC0-1.0

%files
%license LICENSE
%license LICENSE.PHP-3.01
%license LICENSE.Zend-2.0
%license LICENSE.Apache-2.0
%license LICENSE.CC0-1.0
%dir %{_libexecdir}/re2c-tests
%{_libexecdir}/re2c-tests/run
%{_libexecdir}/re2c-tests/data

%changelog
