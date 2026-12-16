#
# spec file for package libseccomp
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


%global pname libseccomp
%global lname   libseccomp2
%global flavor @BUILD_FLAVOR@%nil

%if "%flavor" == "python"
%bcond_without python
%define namesuf -%flavor
%else
%bcond_with python
%define namesuf %nil
%endif

Name:           libseccomp%namesuf
Version:        2.6.2
Release:        0
License:        LGPL-2.1-only
Summary:        A Seccomp (mode 2) helper library
Group:          Development/Libraries/C and C++
URL:            https://github.com/seccomp/libseccomp
Source:         https://github.com/seccomp/libseccomp/releases/download/v%version/libseccomp-%version.tar.gz
Source2:        https://github.com/seccomp/libseccomp/releases/download/v%version/libseccomp-%version.tar.gz.asc
Source3:        %pname.keyring
Source4:        libseccomp-tests.run
Source99:       baselibs.conf
Patch1:         python-pip-packages.patch
Patch2:         make-python-build.patch
Patch3:         modernize-python-build.patch
BuildRequires:  autoconf
BuildRequires:  automake >= 1.11
BuildRequires:  fdupes
BuildRequires:  libtool >= 2
BuildRequires:  pkgconfig
%if %{with python}
BuildRequires:  %python_module Cython >= 0.29
BuildRequires:  %python_module build
BuildRequires:  %python_module pip
BuildRequires:  %python_module setuptools
BuildRequires:  %python_module wheel
BuildRequires:  ca-certificates-mozilla-prebuilt
BuildRequires:  python-rpm-macros
%define python_subpackage_only 1
%python_subpackages
%endif

%description
The libseccomp library provides an interface to the Linux Kernel's
syscall filtering mechanism, seccomp. The libseccomp API abstracts
away the underlying BPF-based syscall filter language and presents a
more conventional function-call based filtering interface.

%package -n %lname
Summary:        An enhanced Seccomp (mode 2) helper library
Group:          System/Libraries

%description -n %lname
The libseccomp library provides an interface to the Linux Kernel's
syscall filtering mechanism, seccomp. The libseccomp API abstracts
away the underlying BPF-based syscall filter language and presents a
more conventional function-call based filtering interface.

%package devel
Summary:        Development files for libseccomp, an enhanced Seccomp (mode 2) helper library
Group:          Development/Libraries/C and C++
Requires:       %lname = %version

%description devel
The libseccomp library provides an interface to the Linux Kernel's
syscall filtering mechanism, seccomp. The libseccomp API abstracts
away the underlying BPF-based syscall filter language and presents a
more conventional function-call based filtering interface.

This package contains the development files for libseccomp.

%package tools
Summary:        Utilities for the seccomp API
Group:          Development/Tools/Debuggers

%description tools
The libseccomp library provides an interface to the Linux Kernel's
syscall filtering mechanism, seccomp.

This subpackage contains debug utilities for the seccomp interface.

%if %{without python}
%package tests
Summary:        Upstream testsuite for libseccomp
Requires:       %{lname} = %{version}-%{release}
Requires:       bash
Requires:       coreutils
Requires:       diffutils
Requires:       gawk
Requires:       grep
Requires:       sed

%description tests
The libseccomp regression testsuite from the same release. It runs the
C test programs against the libseccomp API and uses the bundled helper
tools for the syscall simulations. Run
%{_libexecdir}/libseccomp-tests/run to execute it against the installed
library.
%endif

%if %{with python}
%package -n python-seccomp
Summary:        Python bindings for seccomp
Group:          Development/Tools/Debuggers
BuildRequires:  libseccomp-devel
Requires:       %{lname}

%description -n python-seccomp
The libseccomp library provides an interface to the Linux Kernel's
syscall filtering mechanism, seccomp. The libseccomp API abstracts
away the underlying BPF-based syscall filter language and presents a
more conventional function-call based filtering interface.

This subpackage contains the python3 bindings for seccomp.
%endif

%prep
%autosetup -p1 -n %pname-%version

%if 0%{?qemu_user_space_build}
# The qemu linux-user emulation does not allow executing
# prctl(PR_SET_SECCOMP), which breaks these tests.  Stub them out.
echo 'int main () { return 0; }' >tests/11-basic-basic_errors.c
echo 'int main () { return 0; }' >tests/52-basic-load.c
echo >tests/52-basic-load.py
%endif

%build
autoreconf -fiv
export LD_LIBRARY_PATH="$PWD/src/.libs${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
%if %{with python}
%{python_expand \
  %configure \
    --includedir="%_includedir/%pname" \
    --enable-python \
    --disable-static \
    --disable-silent-rules \
    GPERF=/bin/true \
    PYTHON=$python
%make_build all python-wheel
}
%else
%configure \
    --includedir="%_includedir/%pname" \
    --disable-static \
    --disable-silent-rules \
    GPERF=/bin/true
# Keep the build tree out of the RUNPATH of the shipped test binaries.
sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=|' libtool
%make_build
# Build the regression test programs; TESTS= keeps the harness idle.
%make_build -C tests check TESTS=
%endif

%install
%define _pyproject_wheeldir ./dist
%if %{with python}
prev="$PWD"
cd src/python
%pyproject_install
cd "$prev"
%else
%make_install
%endif
find "%buildroot/%_libdir" -type f -name "*.la" -delete -print
%fdupes %buildroot/%_prefix

%if %{without python}
tdir="%{buildroot}%{_libexecdir}/libseccomp-tests"
mkdir -p "$tdir/bin" "$tdir/tests" "$tdir/tools"
for t in $(sed -n '/^check_PROGRAMS = /,/^$/p' tests/Makefile.am | sed -e 's/^check_PROGRAMS = //' -e 's/\\$//'); do
    test -x "tests/$t" || { echo "missing test binary tests/$t" >&2; exit 1; }
    install -m 0755 "tests/$t" "$tdir/bin/"
done
for t in scmp_arch_detect scmp_api_level scmp_bpf_sim scmp_sys_resolver; do
    src="tools/$t"
    if [ -f "tools/.libs/$t" ]; then
        src="tools/.libs/$t"
    fi
    install -m 0755 "$src" "$tdir/tools/"
done
install -m 0755 tests/regression "$tdir/tests/"
install -m 0644 tests/*.tests tests/*.pfc "$tdir/tests/"
install -m 0755 tests/*.sh "$tdir/tests/"
install -m 0755 "%{SOURCE4}" "$tdir/run"
sed -i 's|@LIBDIR@|%{_libdir}|g' "$tdir/run"
strip --strip-unneeded "$tdir/bin/"* "$tdir/tools/"*
%endif

%check
%if %{with python}
export LD_LIBRARY_PATH="$PWD/src/.libs"
# We really don't want %%make_build here
%{python_expand \
  make PYTHON=$python \
    PYTHONPATH="${PYTHONPATH:+$PYTHONPATH:}%buildroot%{$python_sitearch}" \
    PYTHONDONTWRITEBYTECODE=1 check
}
%endif

%if %{without python}
%ldconfig_scriptlets -n %lname

%files -n %lname
%_libdir/%pname.so.2*
%license LICENSE

%files devel
%_mandir/man3/seccomp_*.3%{?ext_man}
%_includedir/%pname/
%_libdir/%pname.so
%_libdir/pkgconfig/%pname.pc

%files tools
%_bindir/scmp_sys_resolver
%_mandir/man1/scmp_sys_resolver.1%{?ext_man}

%files tests
%{_libexecdir}/libseccomp-tests

%else

%files %{python_files seccomp}
%python_sitearch/seccomp*.so
%python_sitearch/seccomp-%{version}*-info
%endif

%changelog
