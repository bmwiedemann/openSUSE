#
# spec file for package liblouis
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


%define pythons python3
%define sover 20
Name:           liblouis
Version:        3.40.0
Release:        0
Summary:        Two-way braille translator
License:        GPL-3.0-or-later AND LGPL-2.1-or-later
Group:          Productivity/Other
URL:            http://liblouis.io/
Source0:        %{name}-%{version}.tar.xz
Source1:        liblouis-tests-run
BuildRequires:  fdupes
BuildRequires:  libtool
BuildRequires:  libyaml-devel
BuildRequires:  m4
BuildRequires:  makeinfo
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  python3
BuildRequires:  python3-pip
BuildRequires:  python3-pytest
Requires:       liblouis%{sover} = %{version}

%description
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation. New
languages can be added through tables that support a rule- or
dictionary-based approach. Math braille (Nemeth and Marburg) is
supported.

Included are also tools for testing and debugging tables.

%package -n liblouis%{sover}
Summary:        Two-way braille translator
# We used to have a package named liblouis, until 2.4.1.
License:        LGPL-3.0-or-later
Group:          System/Libraries
Requires:       %{name}-data >= %{version}
Provides:       %{name} = %{version}
Obsoletes:      %{name} < %{version}

%description -n liblouis%{sover}
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation. New
languages can be added through tables that support a rule- or
dictionary-based approach. Math braille (Nemeth and Marburg) is
supported.

%package data
Summary:        Data files for the liblouis two-way braille translator
License:        LGPL-3.0-or-later
Group:          System/Libraries
Conflicts:      liblouis2 < 3.3.0
BuildArch:      noarch

%description data
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation.

This package contains data required by main package.

%package tools
Summary:        Tools from the liblouis braille translator package
License:        GPL-3.0-or-later
Group:          Productivity/Other

%description tools
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation.

%package tests
Summary:        Upstream test suite for liblouis
License:        GPL-3.0-or-later AND LGPL-2.1-or-later AND FSFAP
Group:          Productivity/Other
BuildArch:      noarch
Requires:       liblouis-tools = %{version}-%{release}
Requires:       liblouis-data = %{version}
Requires:       bash
Requires:       coreutils
Requires:       grep
Requires:       perl
Requires:       sed

%description tests
The upstream test suite for liblouis. It runs the YAML and braille
specification tests and checks every shipped table against the installed
library and data files.

Run %{_libexecdir}/liblouis-tests/run to execute the suite.

%package doc
Summary:        Documentation for the liblouis braille translator
License:        LGPL-3.0-or-later
Group:          Documentation/Other

%description doc
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation.

%package devel
Summary:        Development files for the liblouis braille translator
License:        LGPL-3.0-or-later
Group:          Development/Libraries/C and C++
Requires:       liblouis%{sover} = %{version}

%description devel
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation. New
languages can be added through tables that support a rule- or
dictionary-based approach. Math braille (Nemeth and Marburg) is
supported.

%package -n python3-louis
Summary:        Python3 bindings for the liblouis braille translator
License:        LGPL-3.0-or-later
Group:          Development/Languages/Python
Requires:       liblouis%{sover} = %{version}

%description -n python3-louis
liblouis is a translator from and to braille. It features support for
computer and literary braille, supports contracted and uncontracted
translation for many languages and has support for hyphenation.

This subpackage contains the Python3 bindings.

%prep
%autosetup -p1

%build
autoreconf -fiv
%configure --disable-static --enable-ucs4
%make_build

# build python binding
pushd python
%pyproject_wheel
popd

%install
%make_install
# doc is only auto-installed when makeinfo is present
%make_install -C doc
find %{buildroot} -type f -name "*.la" -delete -print
%fdupes %{buildroot}%{_datadir}
%fdupes %{buildroot}%{_libdir}

# install python binding
pushd python
%pyproject_install
popd

# install the upstream test suite for the -tests subpackage
testsdir=%{buildroot}%{_libexecdir}/liblouis-tests
mkdir -p "$testsdir/tests/yaml"
# Take the test list from the configured Makefile, so an upstream rename or
# addition is picked up here and a missing file fails the build.
make -C tests -s --eval='print-tests: ; @for t in $(dist_check_SCRIPTS); do echo $$t; done' print-tests > "$testsdir/scripts.list"
make -C tests -s --eval='print-tests: ; @for t in $(dist_yaml_TESTS) $(dist_braille_specs_TESTS); do echo $$t; done' print-tests > "$testsdir/yaml.list"
while read -r f; do
    [ -n "$f" ] || continue
    [ -f "tests/$f" ] || { echo "missing upstream test tests/$f" >&2; exit 1; }
    install -D -m 0755 "tests/$f" "$testsdir/tests/$f"
done < "$testsdir/scripts.list"
while read -r f; do
    [ -n "$f" ] || continue
    [ -f "tests/$f" ] || { echo "missing upstream test tests/$f" >&2; exit 1; }
    install -D -m 0644 "tests/$f" "$testsdir/tests/$f"
done < "$testsdir/yaml.list"
find tests/yaml -maxdepth 1 -type f ! -name '*.yaml' ! -name 'Makefile*' \
    -exec install -D -m 0644 {} "$testsdir/tests/yaml/" \;
cp -a tests/tables tests/tablesWithMetadata "$testsdir/tests/"
# never ship generated automake files: they carry build-tree paths
find "$testsdir/tests" \( -name Makefile -o -name 'Makefile.in' -o -name 'Makefile.am' \) -delete
# resolve_table fixtures are only used by the C unit tests, which this
# subpackage does not ship
rm -rf "$testsdir/tests/tables/resolve_table"
find "$testsdir/tests" -type f -exec chmod 0644 {} +
while read -r f; do
    [ -n "$f" ] || continue
    chmod 0755 "$testsdir/tests/$f"
done < "$testsdir/scripts.list"
install -D -m 0755 %{SOURCE1} "$testsdir/run"
sed -i "s|@DATADIR@|%{_datadir}|g; s|@BINDIR@|%{_bindir}|g" "$testsdir/run"

%post -n liblouis%{sover} -p /sbin/ldconfig
%postun -n liblouis%{sover} -p /sbin/ldconfig

%check
make check %{_smp_mflags}

# run python tests
pushd python
export LOUIS_TABLEPATH=%{buildroot}%{_datadir}/liblouis/tables
export LD_LIBRARY_PATH=%{buildroot}%{_libdir}
python3 -m pytest -v
popd

%files -n liblouis%{sover}
%license COPYING.LESSER
%doc AUTHORS ChangeLog NEWS README
%{_libdir}/*.so.*

%files data
%{_datadir}/liblouis/

%files tools
%license COPYING

%{_bindir}/lou_*

%files tests
%{_libexecdir}/liblouis-tests/

%files doc
%{_infodir}/%{name}.info%{?ext_info}

%files devel
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_includedir}/liblouis

%files -n python3-louis
%{python3_sitelib}/louis/
%{python3_sitelib}/louis-%{version}.dist-info
%{python3_sitelib}/louis

%changelog
