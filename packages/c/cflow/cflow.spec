#
# spec file for package cflow
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Andreas Stieger <Andreas.Stieger@gmx.de>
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


Name:           cflow
Version:        1.8
Release:        0
Summary:        Tool to generate flowcharts for C sources
License:        GPL-3.0-or-later
Group:          Development/Tools/Other
URL:            https://www.gnu.org/software/cflow
Source0:        https://ftp.gnu.org/gnu/cflow/cflow-%{version}.tar.xz
Source1:        https://ftp.gnu.org/gnu/cflow/cflow-%{version}.tar.xz.sig
Source2:        %{name}.keyring
Source3:        cflow-tests-run
BuildRequires:  flex

%description
GNU cflow analyzes a collection of C source files and prints a graph, charting
control flow within the program. GNU cflow is able to produce both direct and
inverted flowgraphs for C sources. Optionally a cross-reference listing can be
generated. Two output formats are implemented: POSIX and GNU (extended). Input
files can optionally be preprocessed before analyzing.

%package tests
Summary:        Upstream testsuite for GNU cflow
License:        GPL-3.0-or-later
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       diffutils
Requires:       findutils
Requires:       gawk
Requires:       grep
Requires:       sed
BuildArch:      noarch

%description tests
This package contains the upstream GNU autotest suite for cflow and a
runner that executes it against the installed cflow binary.

Run the tests with:
    %{_libexecdir}/cflow-tests/run

%prep
%autosetup -p1

%build
%configure \
  --disable-silent-rules
%make_build

%check
%make_build check

%install
%make_install
%find_lang %{name}
install -d %{buildroot}%{_libexecdir}/cflow-tests
install -m 0755 %{_builddir}/%{name}-%{version}/tests/testsuite \
    %{buildroot}%{_libexecdir}/cflow-tests/testsuite
install -m 0755 %{SOURCE3} %{buildroot}%{_libexecdir}/cflow-tests/run
sed -i 's|@BINDIR@|%{_bindir}|' %{buildroot}%{_libexecdir}/cflow-tests/run

%files -f %{name}.lang
%license COPYING
%doc NEWS README AUTHORS
%{_bindir}/%{name}
%{_infodir}/%{name}.info%{?ext_info}
%{_mandir}/man1/%{name}.1%{?ext_man}
%{_datadir}/%{name}

%files tests
%{_libexecdir}/cflow-tests

%changelog
