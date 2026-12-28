#
# spec file for package partio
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


%define sover 1
%define libname libpartio%{sover}
%define pyver python3

Name:           partio
Version:        1.20.0
Release:        0
Summary:        Library for reading/writing/manipulating common animation particle
License:        BSD-3-Clause
URL:            https://github.com/wdas/%{name}
Source:         https://github.com/wdas/%{name}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        partio-tests-run
# PATCH-FIX-UPSTREAM partio-swig-py3.patch -- modernize SWIG interface to Python 3
Patch0:         partio-swig-py3.patch
# PATCH-FIX-OPENSUSE partio-test-datadir.patch -- make the test data and test install directories settable at build time and strip build paths from the test binaries
Patch1:         partio-test-datadir.patch
BuildRequires:  %{pyver}-devel
BuildRequires:  cmake >= 3.15
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  swig
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(glut)
BuildRequires:  pkgconfig(gtest)
BuildRequires:  pkgconfig(zlib)

%description
C++ (with python bindings) library for easily reading/writing/manipulating
common animation particle formats such as PDB, BGEO, PTC.

%package devel
Summary:        Development files for %{name}
Requires:       %{libname} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package doc
Summary:        Documentation files for %{name}
Requires:       %{name} = %{version}-%{release}
BuildArch:      noarch

%description doc
The %{name}-doc contains documentastion for the library.

%package -n %{libname}
Summary:        Core %{name} libraries

%description -n %{libname}
C++ (with python bindings) library for easily reading/writing/manipulating
common animation particle formats such as PDB, BGEO, PTC.

%package -n %{pyver}-%{name}
Summary:        %{summary}
Requires:       %{name} = %{version}-%{release}

%description -n %{pyver}-%{name}
The %{pyver}-%{name} contains Python 3 binding for the library.

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       %{pyver}-%{name} = %{version}-%{release}
Requires:       %{pyver}-pytest
Requires:       coreutils
Requires:       grep
Requires:       sed

%description tests
The upstream functional tests for %{name}. Run them against the
installed library with %{_libexecdir}/%{name}-tests/run.

%prep
%autosetup -p1
# provide a sane library version
sed -i 's:SOVERSION ${PARTIO_VERSION_MAJOR}: SOVERSION ${PARTIO_VERSION_MAJOR} VERSION %{version}:' src/lib/CMakeLists.txt
# fix shebangs
sed -i 's:^#!/usr/bin/env python:#!%{_bindir}/%{pyver}:' src/tools/*.py

%build
%cmake \
 -DCMAKE_PREFIX_PATH=%{_prefix} \
 -DCMAKE_INSTALL_DOCDIR=%{_defaultdocdir}/%{name} \
 -DCMAKE_INSTALL_PARTIO_TESTDIR=%{_libexecdir}/%{name}-tests/bin \
 -DPARTIO_TEST_DATA_DIR=%{_libexecdir}/%{name}-tests/data
%cmake_build

%install
%cmake_install
# Remove files from python directory, that land in %%{_bindir} as well
rm -vf %{buildroot}%{python3_sitearch}/{partedit,partinspect,partjson}.py
# Install the test data and the documented runner for the -tests subpackage
install -d %{buildroot}%{_libexecdir}/%{name}-tests/data
install -m 0644 src/data/* %{buildroot}%{_libexecdir}/%{name}-tests/data/
install -D -m 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/%{name}-tests/run
grep -q '@BINDIR@' %{buildroot}%{_libexecdir}/%{name}-tests/run || { echo '@BINDIR@ placeholder missing' >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|g' %{buildroot}%{_libexecdir}/%{name}-tests/run
# Use an absolute interpreter in the installed Python test scripts and give
# them a .py suffix so that pytest collects testpartio
for f in testpartio testpartjson; do
    src=%{buildroot}%{_libexecdir}/%{name}-tests/bin/$f
    grep -q '^#!.*env python$' "$src" || { echo "unexpected shebang in $src" >&2; exit 1; }
    sed -i '1s|^#!.*env python$|#!%{_bindir}/python3|' "$src"
    mv "$src" "$src.py"
done
# Every CMake-registered test must be installed; a rename fails the build
registered=$(cd build && ctest -N | sed -n 's/^ *Test *# *[0-9][0-9]*: //p')
[ -n "$registered" ] || { echo 'ctest registered no tests' >&2; exit 1; }
registered_list=$(echo $registered)
for t in $registered; do
    if [ ! -x %{buildroot}%{_libexecdir}/%{name}-tests/bin/$t ] &&
       [ ! -x %{buildroot}%{_libexecdir}/%{name}-tests/bin/$t.py ]; then
        echo "test $t is registered but not installed" >&2
        exit 1
    fi
done
# The runner must execute exactly the CMake-registered tests
runner_tests=$(sed -n 's/^tests="\(.*\)"$/\1/p' %{buildroot}%{_libexecdir}/%{name}-tests/run)
[ -n "$runner_tests" ] || { echo 'no test list in the runner' >&2; exit 1; }
for t in $registered; do
    case " $runner_tests " in
        *" $t "*|*" $t.py "*) ;;
        *) echo "test $t is registered but not run" >&2; exit 1 ;;
    esac
done
for t in $runner_tests; do
    b=${t%.py}
    case " $registered_list " in
        *" $b "*) ;;
        *) echo "runner test $t is not registered" >&2; exit 1 ;;
    esac
done
# Fail if an installed test binary still carries this package's build path
if grep -a -r -q 'rpmbuild/BUILD/%{name}-' %{buildroot}%{_libexecdir}/%{name}-tests/bin; then
    echo 'build path in an installed test binary' >&2
    exit 1
fi
%fdupes %{buildroot}

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files
%license LICENSE
%doc README.md
%{_bindir}/part*
%{_datadir}/swig/%{name}.i

%files devel
%{_includedir}/*
%{_libdir}/*.so

%files doc
%doc %{_defaultdocdir}/%{name}/html

%files -n %{libname}
%license LICENSE
%{_libdir}/*.so.*

%files -n %{pyver}-%{name}
%{python3_sitearch}/_%{name}.so
%{python3_sitearch}/*.py

%files tests
%{_libexecdir}/%{name}-tests/

%changelog
