#
# spec file for package capstone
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


%global _lto_cflags %{?_lto_cflags} -ffat-lto-objects
%define sover   5

# The 15.7 repository builds against SLE 15 SP7. Keep that build unchanged
# and enable the tests in Factory and newer only.
%if 0%{?suse_version} > 1500
%global capstone_tests ON
%else
%global capstone_tests OFF
%endif
Name:           capstone
Version:        5.0.9
Release:        0
Summary:        A multi-platform, multi-architecture disassembly framework
License:        BSD-3-Clause
URL:            https://www.capstone-engine.org
Source:         https://github.com/capstone-engine/%{name}/archive/%{version}.tar.gz#/%{name}-%{version}.tar.gz
# PATCH-FIX-UPSTREAM capstone-m68k-insn-name-off-by-one.patch https://github.com/capstone-engine/capstone/commit/7441aee2280516042561035ebca99a600c66d57d
Patch0:         capstone-m68k-insn-name-off-by-one.patch
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools
BuildRequires:  python3-wheel
BuildRequires:  pkgconfig(python3)

%description
Capstone is a disassembly framework.
disasm engine for binary analysis and reversing in the security community.

%package -n libcapstone%{sover}
Summary:        A multi-platform, multi-architecture disassembly framework

%description -n libcapstone%{sover}
Capstone is a disassembly framework.

%package -n libcapstone-devel
Summary:        Development files to build upon libcapstone
Requires:       libcapstone%{sover} = %{version}

%description -n libcapstone-devel
Development files to build upon libcapstone, C language only.

%package -n libcapstone-devel-static
Summary:        Static library for capstone
Requires:       pkgconfig(capstone) = %{version}

%description -n libcapstone-devel-static
Statically linked libcapstone.

%package doc
Summary:        Documentation for capstone, a disassembly framework
BuildArch:      noarch

%description doc
Capstone is a multi-architecture disassembly framework.

%package -n python3-capstone
Summary:        Python bindings for the Capstone disassembly framework
BuildArch:      noarch

%description -n python3-capstone
Capstone is a multi-architecture disassembly framework.

This package contains the Capstone bindings for Python.

%prep
%autosetup -p1

%build
%define __builder ninja
%cmake \
    -DBUILD_SHARED_LIBS=ON \
    -DBUILD_STATIC_LIBS=ON \
    -DCAPSTONE_BUILD_CSTEST=OFF \
    -DCAPSTONE_BUILD_TESTS=%{capstone_tests}
%cmake_build

cd .. # back to the main source directory

pushd bindings/python/ || exit 1
%python3_pyproject_wheel
popd || exit 1

%install
%cmake_install

install -m 755 -d %{buildroot}%{_docdir}/%{name}-doc/docs
install -m 644 -t %{buildroot}%{_docdir}/%{name}-doc/docs docs/README docs/*.pdf

# Available bindings: Java, OCaml, Python2 and Python3 (pure/C)
# Python3 bindings only for now
pushd bindings/python/
%python3_pyproject_install
rm -rf %{buildroot}%{python3_sitelib}/%{name}/include
rm -rf %{buildroot}%{python3_sitelib}/%{name}/lib
popd

# fix pkgconfig file
sed -e '/^archive/d' -e 's|^libdir=.*|libdir=%{_libdir}|' \
    -i %{buildroot}%{_libdir}/pkgconfig/%{name}.pc

%fdupes %{buildroot}

%ldconfig_scriptlets -n libcapstone%{sover}

%if 0%{?suse_version} > 1500
%check
# The test binaries link against the shared library in the build tree.
export LD_LIBRARY_PATH="$PWD/build${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
cd build
ctest --output-on-failure
%endif

%files
%license LICENSE*.TXT
%{_bindir}/cstool

%files -n libcapstone%{sover}
%{_libdir}/lib%{name}.so.%{sover}*

%files -n libcapstone-devel
%{_includedir}/%{name}
%{_libdir}/lib%{name}.so
%{_libdir}/pkgconfig/%{name}.pc
%{_libdir}/cmake/capstone/

%files -n libcapstone-devel-static
%{_libdir}/lib%{name}.a

%files -n python3-capstone
%{python3_sitelib}/%{name}/
%{python3_sitelib}/%{name}-%{version}*-info

%files doc
%license LICENSE*.TXT
%doc ChangeLog README.md
%{_docdir}/%{name}-doc/docs/

%changelog
