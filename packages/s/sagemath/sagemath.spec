#
# spec file for package sagemath
#
# Copyright (c) 2026 SUSE LLC
#
# All modifications and additions made to the file contributed by third parties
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
%define threejs_version r124
Name:           sagemath
Version:        10.10
Release:        0
Summary:        Open Source Mathematics Software
License:        GPL-2.0-or-later
URL:            https://www.sagemath.org
Source0:        https://github.com/sagemath/sage/archive/refs/tags/%{version}.tar.gz#/sage-%{version}.tar.gz
Source1:        https://github.com/sagemath/data-elliptic-curves/raw/refs/tags/v0.8.3/src/elliptic_curve_databases/data/cremona/cremona_mini.db
Source2:        https://raw.githubusercontent.com/sagemath/threejs-sage/refs/tags/%{threejs_version}/build/three.min.js
Patch0:         latte-count.patch
Patch1:         networkx-3.7.patch
Patch2:         pari-2.19.patch
Patch3:         highs-1.16.patch
Patch4:         fix_ntl_coeff_calls_from_pari_macro.patch
Patch5:         eclib-20261021.patch
BuildRequires:  %{python_module Cython}
BuildRequires:  %{python_module IPython}
BuildRequires:  %{python_module Jinja2}
BuildRequires:  %{python_module Sphinx}
BuildRequires:  %{python_module asttokens}
BuildRequires:  %{python_module base >= 3.6}
BuildRequires:  %{python_module build}
BuildRequires:  %{python_module cypari2-devel}
BuildRequires:  %{python_module cysignals-devel}
BuildRequires:  %{python_module decorator}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module executing}
BuildRequires:  %{python_module furo}
BuildRequires:  %{python_module gmpy2}
BuildRequires:  %{python_module iniconfig}
BuildRequires:  %{python_module installer}
BuildRequires:  %{python_module ipykernel}
BuildRequires:  %{python_module ipython-pygments-lexers}
BuildRequires:  %{python_module ipywidgets}
BuildRequires:  %{python_module jupyter-client}
BuildRequires:  %{python_module jupyter-sphinx}
BuildRequires:  %{python_module lrcalc}
BuildRequires:  %{python_module matplotlib}
BuildRequires:  %{python_module memory_allocator}
BuildRequires:  %{python_module meson-python}
BuildRequires:  %{python_module mpmath}
BuildRequires:  %{python_module networkx}
BuildRequires:  %{python_module numpy-devel}
BuildRequires:  %{python_module pexpect}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pkgconfig}
BuildRequires:  %{python_module platformdirs}
BuildRequires:  %{python_module pluggy}
BuildRequires:  %{python_module pplpy}
BuildRequires:  %{python_module primecountpy}
BuildRequires:  %{python_module prompt_toolkit}
BuildRequires:  %{python_module ptyprocess}
BuildRequires:  %{python_module pure-eval}
BuildRequires:  %{python_module pyparsing}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module pyzmq}
BuildRequires:  %{python_module scipy}
BuildRequires:  %{python_module setuptools}
BuildRequires:  %{python_module sphinx-inline-tabs}
BuildRequires:  %{python_module sphinxcontrib-copybutton}
BuildRequires:  %{python_module stack-data}
BuildRequires:  %{python_module traitlets}
BuildRequires:  %{python_module wheel}
BuildRequires:  binutils
#BuildRequires:  mcqd -> lib
BuildRequires:  bliss-devel
BuildRequires:  boost-devel
BuildRequires:  brial-devel
BuildRequires:  c++_compiler
BuildRequires:  c_compiler
BuildRequires:  cblas-devel
BuildRequires:  cddlib-tools
BuildRequires:  cliquer-devel
BuildRequires:  cmake
BuildRequires:  ecl
BuildRequires:  ecl-devel
#BuildRequires:  coxeter --> lib
#BuildRequires:  libcalc2_17_0_0
BuildRequires:  edge-addition-planarity-suite-devel
BuildRequires:  fdupes
BuildRequires:  fflas-ffpack-devel
BuildRequires:  findutils
BuildRequires:  flexiblas-devel
BuildRequires:  flint-devel
BuildRequires:  fplll-devel
BuildRequires:  gap
BuildRequires:  gap-devel
BuildRequires:  gd-devel
BuildRequires:  gfan
BuildRequires:  givaro-devel
BuildRequires:  glpk-devel
BuildRequires:  gmp-devel
BuildRequires:  gmp-ecm
BuildRequires:  gmp-ecm-devel
BuildRequires:  gsl-devel
BuildRequires:  iml-devel
BuildRequires:  jupyter-jupyter_core-filesystem
BuildRequires:  lcalc
BuildRequires:  lcalc-devel
BuildRequires:  libboost_graph-devel
BuildRequires:  libbraiding-devel
BuildRequires:  libec-devel
BuildRequires:  libhighs-devel
BuildRequires:  libhomfly-devel
BuildRequires:  libpng-devel
BuildRequires:  librw-devel
BuildRequires:  linbox-devel
BuildRequires:  mathjax
BuildRequires:  maxima
BuildRequires:  maxima-exec-ecl
BuildRequires:  meson
BuildRequires:  mpc-devel
BuildRequires:  mpfi-devel
BuildRequires:  mpfr-devel
BuildRequires:  nauty
BuildRequires:  ninja
BuildRequires:  ntl-devel
BuildRequires:  openblas-common-devel
BuildRequires:  pari-devel
BuildRequires:  pari-gp
BuildRequires:  pkgconfig
BuildRequires:  ppl-devel
BuildRequires:  python-rpm-macros
BuildRequires:  shared_meataxe-devel
BuildRequires:  singular
BuildRequires:  sirocco-devel
BuildRequires:  symmetrica-devel
BuildRequires:  sympow
BuildRequires:  tachyon
BuildRequires:  zlib-devel
BuildRequires:  pkgconfig(Singular)
BuildRequires:  pkgconfig(bdw-gc)
BuildRequires:  pkgconfig(m4ri)
BuildRequires:  pkgconfig(m4rie)
Requires:       cddlib-tools
Requires:       gap
Requires:       gfan
Requires:       gmp-ecm
Requires:       jupyter-jupyter_core-filesystem
Requires:       lcalc
Requires:       maxima-exec-ecl
Requires:       nauty
Requires:       pari-gp
Requires:       python3-Cython
Requires:       python3-asttokens
Requires:       python3-conway-polynomials
Requires:       python3-cypari2
Requires:       python3-cysignals
Requires:       python3-decorator
Requires:       python3-executing
Requires:       python3-fpylll
Requires:       python3-gmpy2
Requires:       python3-ipykernel
Requires:       python3-ipython
Requires:       python3-ipywidgets
Requires:       python3-jupyter-client
Requires:       python3-lrcalc
Requires:       python3-matplotlib
Requires:       python3-memory_allocator
Requires:       python3-mpmath
Requires:       python3-networkx
Requires:       python3-numpy
Requires:       python3-pexpect
Requires:       python3-Pillow
Requires:       python3-pkgconfig
Requires:       python3-platformdirs
Requires:       python3-pplpy
Requires:       python3-primecountpy
Requires:       python3-prompt_toolkit
Requires:       python3-ptyprocess
Requires:       python3-pure-eval
Requires:       python3-requests
Requires:       python3-scipy
Requires:       python3-six
Requires:       python3-Sphinx
Requires:       python3-sympy
Requires:       python3-traitlets
Requires:       python3-base
Requires:       singular
Requires:       sympow
Requires:       tachyon
Provides:       sage = %{version}

%description
SageMath is a free open-source mathematics software system.

%package devel
Summary:        Header files of %{name}
Requires:       %{name} = %{version}
Requires:       python3-base

%description devel
Header files for SageMath mathematics software system.

%package doc
Summary:        Documentation of %{name}
Requires:       %{name} = %{version}
Requires:       mathjax
BuildArch:      noarch

%description doc
HTML documentation for SageMath mathematics software system.

%prep
%autosetup -n sage-%{version} -p1

%build
# strict C17 compilation hides the POSIX sigjmp_buf declaration breaking building agains pari
export CFLAGS="-D_POSIX_C_SOURCE=200809L"
export CPPFLAGS="-D_POSIX_C_SOURCE=200809L"
# spec-cleaner will mess this up otherwise as nodejs_sitelib is not defined
%define nodejs_sitelib %{_prefix}/lib/node_modules
export MATHJAX_DIR="%{nodejs_sitelib}/mathjax/es5/"
%pyproject_wheel

#sources have their own build folder and the build step removes stuff, so re-add it
tar xzvf %{SOURCE0} --strip-components=1 sage-%{version}/build

# install sagemath into venv for tests and doc generation
%{python_expand # <-- don't remove this #
    python%{$python_bin_suffix} -m venv --system-site-packages test-env
    ./test-env/bin/python%{$python_bin_suffix} -m installer ./build/*.whl
    ln -sf $(pwd)/configure.ac ./test-env/lib64/python%{$python_bin_suffix}
    ln -s $(pwd)/build/sage_bootstrap test-env/lib/python%{$python_bin_suffix}/site-packages/
}

# building docs requires cremona to be "installed"
mkdir -p ./test-env/share/cremona/
ln -s %{SOURCE1} ./test-env/share/cremona/

# trick meson to use venv
cp ./build/meson-python-native-file.ini{,.back}
cat <<EOF > build/meson-python-native-file.ini
[binaries]
python = '$(pwd)/test-env/bin/python%{python_bin_suffix}'
EOF

meson compile -C build doc-html

# use system python again
cp ./build/meson-python-native-file.ini{.back,}

%install
%pyproject_install
find %{buildroot} -name "*.so" | xargs strip

# remove useless shebang lines
%{python_expand #
    %python_expand %python3_fix_shebang_path %{buildroot}%{$python_sitearch}
    sed -i -e 's_#!%{_bindir}/env .*__' %{buildroot}%{$python_sitearch}/sage/ext_data/nbconvert/postprocess.py
    chmod -x %{buildroot}%{$python_sitearch}/sage/ext_data/nbconvert/postprocess.py
    rm %{buildroot}%{$python_sitearch}/sage/ext_data/pari/dokchitser/testall
}

mkdir -p "%{buildroot}%{_datadir}/doc/sage"
cp -r ./build/src/doc/html "%{buildroot}%{_datadir}/doc/sage"

# install cremona ECC db
install -Dm644 %{SOURCE1} "%{buildroot}%{_datadir}/cremona/cremona_mini.db"

# install threejs-sage
install -Dm644 %{SOURCE2} "%{buildroot}%{_datadir}/threejs-sage/%{threejs_version}/three.min.js"
echo "%{threejs_version}" > "%{buildroot}%{_datadir}/threejs-sage/version"
%python_expand ln -sf %{_datadir}/threejs-sage/version %{buildroot}%{$python_sitearch}/sage/ext_data/threejs/threejs-version.txt

find %{buildroot} -type f -name ".buildinfo" -delete
%python_expand %fdupes %{buildroot}%{$python_sitearch}
%python_expand %fdupes %{buildroot}%{_datadir}/doc/sage

%check
%python_expand ./test-env/bin/python%{$python_bin_suffix} -m pytest -v

%files
%doc README.md
%license COPYING.txt
%{python_sitearch}/sage
%{python_sitearch}/%{name}-%{version}.dist-info
%{_datadir}/jupyter/kernels/sagemath/
%{_datadir}/cremona
%{_datadir}/threejs-sage
%{_bindir}/sage
%exclude %{python_sitearch}/sage/*/*.h
%exclude %{python_sitearch}/sage/*/*/*.h
%exclude %{python_sitearch}/sage/*/*/*/*.h
%exclude %{python_sitearch}/sage/*/*/*.c
%exclude %{python_sitearch}/sage/*/*/*/*/*.c

%files doc
%{_datadir}/doc/sage

%files devel
%{python_sitearch}/sage/*/*.h
%{python_sitearch}/sage/*/*/*.h
%{python_sitearch}/sage/*/*/*.c
%{python_sitearch}/sage/*/*/*/*/*.c

%changelog
