#
# spec file for package virt-what
#
# Copyright (c) 2025 SUSE LLC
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


Name:           virt-what
Version:        1.27
Release:        0
Summary:        Detect if running in a virtual machine
License:        GPL-2.0-or-later
Group:          System/Console
URL:            https://people.redhat.com/~rjones/virt-what
Source0:        https://people.redhat.com/~rjones/%{name}/files/%{name}-%{version}.tar.gz
Source1:        https://people.redhat.com/~rjones/%{name}/files/%{name}-%{version}.tar.gz.sig
Source2:        %{name}.keyring
Source3:        %{name}-tests.run
Source4:        %{name}.rpmlintrc
Requires:       util-linux
Requires:       which
%ifarch %{ix86} x86_64 aarch64 %{arm}
Requires:       dmidecode
%endif
# for pod2man
%if 0%{?suse_version}
BuildRequires:  perl
%else
BuildRequires:  perl-podlators
%endif

%description
This is a collection of scripts which you can use to work out what
sort of virtualization you are running inside.  Please read the manual
page virt-what(1) to find out how to use it.  This file is for
developers and people compiling from source.

%package tests
Summary:        Upstream testsuite for virt-what
License:        GPL-2.0-or-later
BuildArch:      noarch
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       sed
Requires:       which

%description tests
The upstream testsuite for virt-what. It runs the installed virt-what
against recorded /proc and dmidecode data for many hypervisors and
containers. Run %{_libexecdir}/%{name}-tests/run to test the installed
package.

%prep
%setup -q

%build
%configure
%make_build

%install
%make_install

# Ship the upstream shell testsuite and the runner for the -tests package.
install -d %{buildroot}%{_libexecdir}/%{name}-tests
cp -a tests %{buildroot}%{_libexecdir}/%{name}-tests/
find %{buildroot}%{_libexecdir}/%{name}-tests/tests \
    \( -name 'Makefile' -o -name 'Makefile.am' -o -name 'Makefile.in' \
       -o -name '.gitignore' \) -delete
# test.sh has no shebang (upstream runs it with $(SHELL)); the recorded
# sbin helpers are scripts and must be executable for PATH lookup.
find %{buildroot}%{_libexecdir}/%{name}-tests/tests -name test.sh \
    -exec chmod 0644 {} +
find %{buildroot}%{_libexecdir}/%{name}-tests/tests -path '*/sbin/*' \
    -type f -exec chmod 0755 {} +
install -m 0755 %{SOURCE3} %{buildroot}%{_libexecdir}/%{name}-tests/run
grep -q '@SBINDIR@' %{buildroot}%{_libexecdir}/%{name}-tests/run || {
    echo "%{name}: @SBINDIR@ not in the installed runner" >&2
    exit 1
}
sed -i 's|@SBINDIR@|%{_sbindir}|g' %{buildroot}%{_libexecdir}/%{name}-tests/run
# The shipped list must equal the build system's tests= list, so a test
# directory dropped or renamed upstream cannot shrink the suite silently.
( cd %{buildroot}%{_libexecdir}/%{name}-tests/tests && for d in */ ; do
    if [ ! -f "${d}test.sh" ]; then
        echo "%{name}: missing test.sh in tests/${d}" >&2
        exit 1
    fi
    echo "${d%/}"
done ) > %{buildroot}%{_libexecdir}/%{name}-tests/tests.list || exit 1
LC_ALL=C sort -o %{buildroot}%{_libexecdir}/%{name}-tests/tests.list \
    %{buildroot}%{_libexecdir}/%{name}-tests/tests.list
expected=$(sed -n 's/^tests = //p' tests/Makefile \
    | tr -s '[:space:]' '\n' | sed '/^$/d' | LC_ALL=C sort)
actual=$(LC_ALL=C sort %{buildroot}%{_libexecdir}/%{name}-tests/tests.list)
[ -n "$expected" ] || {
    echo "%{name}: empty tests= list in tests/Makefile" >&2
    exit 1
}
if [ "$expected" != "$actual" ]; then
    echo "%{name}: tests.list differs from the tests= list in tests/Makefile" >&2
    echo "$expected" > %{buildroot}%{_libexecdir}/%{name}-tests/.expected
    diff -u %{buildroot}%{_libexecdir}/%{name}-tests/.expected \
        %{buildroot}%{_libexecdir}/%{name}-tests/tests.list >&2 || :
    rm -f %{buildroot}%{_libexecdir}/%{name}-tests/.expected
    exit 1
fi

%check
%make_build check

%files
%license COPYING
%doc README
%{_sbindir}/virt-what
%{_sbindir}/virt-what-cvm
%{_mandir}/man1/virt-what.1%{?ext_man}
%{_mandir}/man1/virt-what-cvm.1.gz
%{_libexecdir}/virt-what-cpuid-helper

%files tests
%license COPYING
%dir %{_libexecdir}/%{name}-tests
%{_libexecdir}/%{name}-tests/run
%{_libexecdir}/%{name}-tests/tests.list
%{_libexecdir}/%{name}-tests/tests/

%changelog
