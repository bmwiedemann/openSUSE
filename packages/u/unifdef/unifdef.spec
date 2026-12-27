#
# spec file for package unifdef
#
# Copyright (c) 2022 SUSE LLC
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


Name:           unifdef
Summary:        Removes ifdefs from C files
License:        BSD-2-Clause
Group:          Development/Libraries/C and C++
Version:        2.12
Release:        0
URL:            https://dotat.at/prog/unifdef/
Source:         https://dotat.at/prog/unifdef/unifdef-%{version}.tar.xz
Source1:        unifdef-tests-run
Source2:        unifdef-tests-rpmlintrc
Patch0:         fix-fgets-.-size-1.patch
Patch1:         constexpr.patch
BuildRequires:  xz

%description
Unifdef is useful for removing ifdef'ed lines from a file while otherwise
leaving the file alone.  Unifdef acts on #ifdef, #ifndef, #else, and #endif
lines, and it knows only enough about C to know when one of these is
inactive because it is inside a comment, or a single or double quote.

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       sed
BuildArch:      noarch

%description tests
The upstream test suite for unifdef, run against the installed tools.
Run %{_libexecdir}/unifdef-tests/run to test the installed unifdef and
unifdefall.

%prep
%autosetup -p1
sed -i Makefile \
	-e 's,^\(prefix\).*=.*,\1 =\t%{_prefix},' \
	-e 's,^\(bindir\).*=.*,\1 =\t%{_bindir},' \
	-e 's,^\(mandir\).*=.*,\1 =\t%{_mandir},'

%build
make CFLAGS="%optflags"

%check
make test

%install
%{?make_install} %{!?make_install:make install DESTDIR=%{buildroot}}

# Install the upstream testsuite for the -tests subpackage.
t=%{buildroot}%{_libexecdir}/unifdef-tests
install -d "$t"
cp -a tests "$t"/
rm -f "$t"/tests/*.out "$t"/tests/*.err "$t"/tests/*.rc
install -m 0755 %{SOURCE1} "$t"/run
grep -q '@BINDIR@' "$t"/run || { echo '@BINDIR@ not in runner' >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|g' "$t"/run
for f in "$t"/tests/if*-a.sh; do
	grep -q 'unifdefall\.sh' "$f" || { echo "unifdefall.sh not in $f" >&2; exit 1; }
	sed -i 's/unifdefall\.sh/unifdefall/g' "$f"
done

%files
%license COPYING
%doc Changelog README
%{_bindir}/unifdef
%{_bindir}/unifdefall
%{_mandir}/man1/unifdef.1*
%{_mandir}/man1/unifdefall.1*

%files tests
%dir %{_libexecdir}/unifdef-tests
%dir %{_libexecdir}/unifdef-tests/tests
%{_libexecdir}/unifdef-tests/run
%{_libexecdir}/unifdef-tests/tests/*

%changelog
