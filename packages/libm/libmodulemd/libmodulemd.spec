#
# spec file for package libmodulemd
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2020-2023 Neal Gompa <ngompa13@gmail.com>.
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


%global majorversion 2
%global minorversion 15
%global patchversion 4
%global majorminorversion %{majorversion}.%{minorversion}
%global nsversion %{majorversion}.0

%global libmodulemd_version %{majorminorversion}%{?patchversion:.%{patchversion}}

%global libname %{name}%{majorversion}
%global devname %{name}-devel
%global girname typelib-1_0-Modulemd-%{majorversion}_0

Name:           libmodulemd
Version:        %{libmodulemd_version}
Release:        0
Summary:        Module metadata manipulation library
License:        MIT
Group:          System/Packages
URL:            https://github.com/fedora-modularity/libmodulemd
Source0:        %{url}/releases/download/%{libmodulemd_version}/modulemd-%{libmodulemd_version}.tar.xz
Source1:        libmodulemd-tests-run
Source2:        libmodulemd-tests.rpmlintrc

BuildRequires:  %{python_module gobject}
BuildRequires:  gcc
BuildRequires:  glib2-doc
BuildRequires:  help2man
BuildRequires:  meson >= 0.47.0
BuildRequires:  python-rpm-macros
BuildRequires:  rpm-devel
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gobject-introspection-1.0)
BuildRequires:  pkgconfig(gtk-doc)
BuildRequires:  pkgconfig(yaml-0.1)
# For tests
BuildRequires:  gcc-c++

%define python_subpackage_only 1
%python_subpackages

%description
C Library for manipulating module metadata files.

%package -n modulemd-validator
Summary:        Tool for validating modulemd data
Group:          System/Packages
Requires:       %{libname}%{?_isa} = %{libmodulemd_version}-%{release}

%description -n modulemd-validator
The modulemd-validator tool provides the facility for verifying
constructed modulemd data is correct and usable.

%package -n python-%{name}
Summary:        Python 3 bindings for %{name}
Group:          Development/Libraries/Python
Requires:       %{girname}%{?_isa} = %{libmodulemd_version}-%{release}
Requires:       python-gobject
Requires:       python-six

%description -n python-%{name}
This package provides the Python 3 bindings for %{name}.

%package tests
Summary:        Upstream testsuite for %{name}
License:        MIT
Requires:       %{libname}%{?_isa} = %{libmodulemd_version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       modulemd-validator = %{libmodulemd_version}-%{release}
Requires:       python3-%{name} = %{libmodulemd_version}-%{release}
Requires:       sed

%description tests
The upstream test suite for %{name}. It runs against the installed
library, the installed modulemd-validator tool and the installed Python
bindings.

Run %{_libexecdir}/%{name}-tests/run to run the tests.

%package -n %{libname}
Summary:        Main library for %{name}
Group:          System/Libraries

%description -n %{libname}
This package provides the main library for applications
that use %{name}.

%package -n %{girname}
Summary:        GObject Introspection interface description for %{name}
Group:          System/Libraries
Requires:       %{libname}%{?_isa} = %{libmodulemd_version}-%{release}

%description -n %{girname}
This package provides the GObject Introspection typelib interface
for applications to use %{name}.

%package -n %{devname}
Summary:        Development files for %{name}
Group:          Development/Libraries/C and C++
Requires:       %{girname}%{?_isa} = %{libmodulemd_version}-%{release}
Requires:       %{libname}%{?_isa} = %{libmodulemd_version}-%{release}

%description -n %{devname}
This package provides files for developing applications to use %{name}.

%prep
%autosetup -p1 -n modulemd-%{libmodulemd_version}

%build
%meson
%meson_build

%check
export LC_CTYPE=C.utf8
# Don't run tests on ARM and RISC-V for now. There are problems
# with performance on the builders and often these time out.
%ifnarch %{arm} aarch64 riscv64
%meson_test
%endif

%install
%meson_install

%{python_expand #
install -Dpm 0644 bindings/python/gi/overrides/Modulemd.py %{buildroot}%{$python_sitearch}/gi/overrides/Modulemd.py
}

testdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d "$testdir/bin" "$testdir/data" "$testdir/python/ModulemdTests"
for t in buildconfig buildopts common component_module component_rpm \
	compression context defaults defaultsv1 dependencies limits module \
	module_index module_index_merger modulestream obsoletes packagerv3 \
	parse_int64 profile quoting rpm_map service_level translation \
	translation_entry variant_deep_copy libmodulemd_tests.so \
	test-modulemd-validator
do
	install -m 0755 "%{_vpath_builddir}/modulemd/$t" "$testdir/bin/"
done
cp -a modulemd/tests/test_data yaml_specs "$testdir/data/"
install -m 0644 modulemd/tests/ModulemdTests/*.py "$testdir/python/ModulemdTests/"
sed -i '1{/^#!/d}' "$testdir"/python/ModulemdTests/*.py
install -Dpm 0755 %{SOURCE1} "$testdir/run"
grep -q '@BINDIR@' "$testdir/run" || { echo '@BINDIR@ not in runner' >&2; exit 1; }
grep -q '@LIBDIR@' "$testdir/run" || { echo '@LIBDIR@ not in runner' >&2; exit 1; }
sed -i -e 's|@BINDIR@|%{_bindir}|g' -e 's|@LIBDIR@|%{_libdir}|g' "$testdir/run"

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files -n modulemd-validator
%license COPYING
%doc README.md
%{_bindir}/modulemd-validator
%{_mandir}/man1/modulemd-validator.1*

%files %{python_files %{name}}
%{python_sitearch}/gi/overrides/Modulemd.py

%files tests
%license COPYING
%{_libexecdir}/%{name}-tests

%files -n %{libname}
%license COPYING
%doc README.md
%{_libdir}/%{name}.so.%{majorversion}*

%files -n %{girname}
%{_libdir}/girepository-1.0/Modulemd-%{nsversion}.typelib

%files -n %{devname}
%{_libdir}/%{name}.so
%{_libdir}/pkgconfig/modulemd-%{nsversion}.pc
%{_includedir}/modulemd-%{nsversion}/
%{_datadir}/gir-1.0/Modulemd-%{nsversion}.gir
%{_datadir}/gtk-doc/html/modulemd-%{nsversion}/

%changelog
