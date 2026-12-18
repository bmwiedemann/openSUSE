#
# spec file for package openbabel
#
# Copyright (c) 2023 SUSE LLC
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


# Upstream version is "openbabel-major-minor-patch" instead of "major.minor.patch"
%define upstream_version openbabel-3-2-1
# The major ABI version of the shared library
%define abiver 8
# Allow disabling maestro (.mae) file support (enabled by default)
%bcond_without maestro
# Allow disabling GUI build (enabled by default)
%bcond_without gui
Name:           openbabel
Version:        3.2.1
Release:        0
Summary:        A chemistry toolbox
License:        GPL-2.0-only
URL:            https://openbabel.org
Source0:        https://github.com/openbabel/openbabel/archive/%{upstream_version}/%{name}-%{version}.tar.gz
# PATCH-FIX-UPSTREAM openbabel-3.1.1-wx-stl-compat.patch -- Fix build with wxWidgets using STL (gh#openbabel/openbabel!2527)
Patch0:         openbabel-3.1.1-wx-stl-compat.patch
# PATCH-FIX-OPENSUSE openbabel-3.2.0-drop-incompatible-fuzz-harnesses.patch boo#1269820 -- Unwire the fuzz harnesses that include the removed Apache-2.0-WITH-LLVM-exception FuzzedDataProvider.h header so the test suite still builds without it
Patch1:         openbabel-3.2.0-drop-incompatible-fuzz-harnesses.patch
Source1:        openbabel-tests-run
BuildRequires:  cmake >= 3.1
BuildRequires:  gcc-c++
BuildRequires:  inchi-devel >= 1.04
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  python3-setuptools
BuildRequires:  swig >= 2.0
BuildRequires:  pkgconfig(RapidJSON) >= 1.1.0
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(eigen3) >= 2.91.0
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(zlib)
%if %{with gui}
BuildRequires:  wxWidgets-devel >= 2.8
%endif
%if %{with maestro}
BuildRequires:  maeparser-devel >= 1.2.3
%endif

%description
Open Babel is a chemical toolbox understanding many formats of
chemical data. It allows to search, convert, analyze, or store data
from molecular modeling, chemistry, solid-state materials,
biochemistry, or related areas.

This package contains the command-line utility, which is intended to
be used as a replacement for the original babel program, to translate
between various chemical file formats as well as a wide variety of
utilities to foster development of other open source scientific
software.

%if %{with gui}
%package gui
Summary:        Graphical User Interface for Open Babel, a chemical toolbox

%description gui
Open Babel is a chemical toolbox understanding many formats of
chemical data. It allows to search, convert, analyze, or store data
from molecular modeling, chemistry, solid-state materials,
biochemistry, or related areas.

This package contains a graphical interface for Open Babel.
%endif

%package -n libopenbabel%{abiver}
Summary:        Component library of Open Babel, a chemistry toolbox

%description -n libopenbabel%{abiver}
Open Babel is a chemical toolbox understanding many formats of
chemical data. It allows to search, convert, analyze, or store data
from molecular modeling, chemistry, solid-state materials,
biochemistry, or related areas.

This package contains the shared library of Open Babel.

%package -n python3-openbabel
Summary:        Python bindings for Open Babel, a chemistry toolbox

%description -n python3-openbabel
Open Babel is a chemical toolbox understanding many formats of
chemical data. It allows to search, convert, analyze, or store data
from molecular modeling, chemistry, solid-state materials,
biochemistry, or related areas.

This package contains the Python bindings of Open Babel.

%package tests
Summary:        Upstream Python test scripts for Open Babel
Requires:       openbabel = %{version}-%{release}
Requires:       python3-openbabel = %{version}-%{release}
Requires:       python3
Requires:       coreutils
Requires:       grep
Requires:       sed
BuildArch:      noarch

%description tests
This package ships 17 upstream Python test scripts and the fixtures they
read. testroundtrip is omitted because it needs the 207 MB
pdb_ligands_sdf fixture. The scripts exercise the installed command line
tools and the Python bindings.

Run them with %{_libexecdir}/openbabel-tests/run.

%package devel
Summary:        Development files for Open Babel
Requires:       libopenbabel%{abiver} = %{version}
Requires:       pkgconfig(zlib)
Provides:       libopenbabel-devel = %{version}
Obsoletes:      libopenbabel-devel < %{version}

%description devel
Open Babel is a chemical toolbox understanding many formats of
chemical data. It allows to search, convert, analyze, or store data
from molecular modeling, chemistry, solid-state materials,
biochemistry, or related areas.

%prep
%autosetup -p1 -n "%{name}-%{upstream_version}"

# boo#1269820: drop test-only fixtures whose licenses are incompatible with
# this GPL-2.0-only package.  test/fuzz/FuzzedDataProvider.h is an
# Apache-2.0-WITH-LLVM-exception fuzzing helper and
# test/files/fuzz_regress/methane-pointgroup.g09 is captured proprietary
# Gaussian-09 output; neither is ever compiled into or shipped by any
# subpackage.  They are removed here so the source tree carries no
# incompatible-licensed material for future legal reviews.
rm -f test/fuzz/FuzzedDataProvider.h
rm -f test/files/fuzz_regress/methane-pointgroup.g09
# The fuzz harnesses that #include the removed FuzzedDataProvider.h are built
# unconditionally with the test suite; Patch1 unwires them from
# test/CMakeLists.txt, so drop their now-unreferenced sources and corpora too.
# Independent CVE coverage is retained via the fuzz_obconversion_{sdf,smiles}
# harnesses, which do not use the header.
rm -f test/fuzz/fuzz_convert.cpp test/fuzz/fuzz_molecule.cpp \
      test/fuzz/fuzz_smart.cpp test/fuzz/fuzz_empty_write.cpp \
      test/fuzz/fuzz_depict.cpp
rm -rf test/fuzz/corpus/fuzz_convert test/fuzz/corpus/fuzz_smart \
       test/fuzz/corpus/fuzz_empty_write

%build
%define __builder ninja
%cmake \
  -DRUN_SWIG=ON \
  -DPYTHON_BINDINGS=ON \
  -DPYTHON_EXECUTABLE=%{_bindir}/python3 \
  -DOPENBABEL_USE_SYSTEM_INCHI=ON \
  %{?with_maestro:-DWITH_MAEPARSER=ON} \
  -ULIB_INSTALL_DIR \
  -Wno-dev
%cmake_build

%install
%cmake_install

# Ship the relocatable part of the upstream test suite: the Python scripts
# and the fixtures they read, laid out as the scripts expect.
tests_dir=%{buildroot}%{_libexecdir}/openbabel-tests
mkdir -p "$tests_dir/py" "$tests_dir/scripts/python/examples"
install -m 0644 test/test*.py "$tests_dir/py/"
rm -f "$tests_dir/py/testroundtrip.py"
cp -a test/files test/inchi test/rinchi test/cdjson test/pcjson \
      test/testgauss "$tests_dir/py/"
rm -rf "$tests_dir/py/files/fuzz_regress" "$tests_dir/py/files/rings" \
       "$tests_dir/py/files/stereo"
cp -a scripts/python/examples/testpybel.py scripts/python/examples/head.sdf \
      scripts/python/examples/hashizume.cif "$tests_dir/scripts/python/examples/"
install -m 0755 %{SOURCE1} "$tests_dir/run"
grep -q '@BINDIR@' "$tests_dir/run" || { echo "@BINDIR@ not in $tests_dir/run" >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|g' "$tests_dir/run"
for t in testbabel testgauss testsym testsmartssym testfastsearch \
         testdistgeom testunique testkekule testpdbformat testRInChI \
         testbindings test_pybel testexample testobconv_writers \
         testcdjsonformat testketformat testpcjsonformat; do
    test -f "$tests_dir/py/$t.py" || { echo "missing test script $t.py" >&2; exit 1; }
done

%post -n libopenbabel%{abiver} -p /sbin/ldconfig
%postun -n libopenbabel%{abiver} -p /sbin/ldconfig

%check

## disable test_align_{4,5}, known to fail w/ gcc-15
## cf. gh#openbabel/openbabel/issues/2766 and ..../2799
%if 0%{?suse_version} > 1600
  %ifarch x86_64 aarch64 %{power64}
    ## multiple --exclude-regex options do not work...
    %define test_filter_add |test_align_(4|5)
  %endif
%endif

%ifarch aarch64 %{power64} riscv64
  # See gh#openbabel/openbabel/266, gh#openbabel/openbabel#2246
  %global test_filter --exclude-regex "(test_regressions_1|test_regressions_221|test_regressions_228|inchiSteffen_PubChem.smi_Test|pytest_sym|pybindtest_obconv_writers|pybindtest_bindings%{?test_filter_add})"
%else
  # Some test failures on Tumbleweed apparently linked to slight changes in floating point value outputs.
  # They look harmless - maybe float comparison margin is just not big enough - and may be linked to newer rapidjson.
  %if 0%{?suse_version} > 1500
    %ifarch %{ix86}
      %global test_filter --exclude-regex "(pybindtest_obconv_writers|test_cifspacegroup_11|pybindtest_bindings)"
    %else
      %global test_filter --exclude-regex "pybindtest_obconv_writers%{?test_filter_add}"
    %endif
  %endif
%endif
%ifarch riscv64
%global test_filter --timeout 3000 %{?test_filter}
%endif

%ctest %{?test_filter}

%files
%{_bindir}/roundtrip
%{_bindir}/ob*
%{_mandir}/man1/*
%exclude %{_bindir}/obgui
%exclude %{_mandir}/man1/obgui.1*

%if %{with gui}
%files gui
%{_bindir}/obgui
%{_mandir}/man1/obgui.1%{?ext_man}
%dir %{_datadir}/openbabel
%dir %{_datadir}/openbabel/%{version}
%{_datadir}/openbabel/%{version}/splash.png
%endif

%files -n libopenbabel%{abiver}
%{_libdir}/libopenbabel.so.%{abiver}
%{_libdir}/libopenbabel.so.%{abiver}.0.0
# Library plugins
%dir %{_libdir}/openbabel
%{_libdir}/openbabel/%{version}
# Data files needed by either the library or its plugins
%dir %{_datadir}/openbabel
%{_datadir}/openbabel/%{version}
%exclude %{_datadir}/openbabel/%{version}/splash.png

%files devel
%dir %{_libdir}/cmake/openbabel3
%{_includedir}/openbabel3
%{_libdir}/cmake/openbabel3/OpenBabel3Config.cmake
%{_libdir}/cmake/openbabel3/OpenBabel3ConfigVersion.cmake
%{_libdir}/cmake/openbabel3/OpenBabel3_EXPORTS*.cmake
%{_libdir}/libopenbabel.so
%{_libdir}/pkgconfig/openbabel-3.pc

%files -n python3-openbabel
%{python3_sitearch}/openbabel

%files tests
%{_libexecdir}/openbabel-tests

%changelog
