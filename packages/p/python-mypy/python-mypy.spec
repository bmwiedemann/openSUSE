#
# spec file for package python-mypy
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


%global flavor @BUILD_FLAVOR@%{nil}
%if "%{flavor}" == "doc"
%define psuffix -doc
%bcond_without docs
%bcond_with test
%else
%define psuffix %{nil}
%bcond_with docs
%bcond_without test
%endif

%define types_psutil_version 7.2.2.20260508
%define types_setuptools_version 82.0.0.20260508
%define hatchling_version 1.18.0
%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
%{?sle15_python_module_pythons}
Name:           python-mypy%{psuffix}
Version:        2.4.0
Release:        0
%if %{with docs}
Summary:        Documentation for mypy
%else
Summary:        Optional static typing for Python
%endif
License:        MIT
URL:            https://www.mypy-lang.org/
Source0:        https://files.pythonhosted.org/packages/source/m/mypy/mypy-%{version}.tar.gz
# License Source1: Apache-2.0. Only for the test suite, not packaged here.
Source1:        https://files.pythonhosted.org/packages/source/t/types_psutil/types_psutil-%{types_psutil_version}.tar.gz
# License Source2: Apache-2.0. Only for the test suite, not packaged here.
Source2:        https://files.pythonhosted.org/packages/source/t/types_setuptools/types_setuptools-%{types_setuptools_version}.tar.gz
Source99:       python-mypy-rpmlintrc
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
BuildArch:      noarch
%if !%{with docs}
BuildRequires:  %{python_module ast-serialize >= 0.11.2}
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module exceptiongroup}
BuildRequires:  %{python_module librt >= 0.16.0}
BuildRequires:  %{python_module mypy_extensions >= 1.0.0}
BuildRequires:  %{python_module pathspec >= 1.0.0}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 77.0.3}
BuildRequires:  %{python_module tomli >= 1.1.0}
BuildRequires:  %{python_module typing_extensions >= 4.16.0}
BuildRequires:  %{python_module wheel}
# Now requires sqlite3, so full-fat python
Requires:       python
Requires:       python-ast-serialize >= 0.11.2
Requires:       python-librt >= 0.16.0
Requires:       python-mypy_extensions >= 1.0.0
Requires:       python-pathspec >= 1.0.0
Requires:       python-typing_extensions >= 4.16.0
Requires:       (python-tomli >= 1.1.0 if python-base < 3.11)
Suggests:       python-psutil >= 4.0
%if "%{python_flavor}" == "python3" || "%{?python_provides}" == "python3"
Provides:       mypy = %{version}
Obsoletes:      mypy < %{version}
%endif
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
%endif
%if %{with test}
BuildRequires:  %{python_module attrs >= 18}
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module filelock >= 3.3}
BuildRequires:  %{python_module importlib-metadata >= 4.6.1}
BuildRequires:  %{python_module lxml >= 4}
BuildRequires:  %{python_module psutil >= 4}
BuildRequires:  %{python_module pytest >= 8.1}
BuildRequires:  %{python_module pytest-xdist >= 1.34}
BuildRequires:  %{python_module testsuite}
BuildRequires:  %{python_module virtualenv >= 20.6}
BuildRequires:  gcc-c++
%endif
%if %{with docs}
# SECTION docs
BuildRequires:  python3-mypy = %{version}
BuildRequires:  python3-Sphinx
BuildRequires:  python3-furo
BuildRequires:  python3-myst-parser
BuildRequires:  python3-sphinx-inline-tabs
BuildRequires:  python3-sphinx_rtd_theme
# /SECTION
%endif
%if !%{with docs}
%python_subpackages
%endif

%description
%if %{with docs}
HTML documentation for mypy, an optional static type checker for Python.
%else
Mypy is an optional static type checker for Python that aims to
combine the benefits of both dynamic (or "duck") typing as well as
static typing.

Mypy type checks standard Python programs. It can catch many
programming errors by analyzing programs without having to run them.
There is basically no runtime overhead when run using any Python VM.
Mypy's type system features type inference, gradual typing, generics
and union types.
%endif

%prep
%setup -q -a1 -n mypy-%{version}
%setup -q -T -D -a2 -n mypy-%{version}

sed -i '/env python3/d' ./mypy/stubgenc.py
sed -i '/env python3/d' ./mypy/stubgen.py

mkdir mystubs
mv types_setuptools-%{types_setuptools_version}/setuptools-stubs* mystubs/
mv types_psutil-%{types_psutil_version}/psutil-stubs* mystubs/

# "E: wrong-script-end-of-line-encoding" and "E: spurious-executable-perm", file is not needed anyways
rm docs/make.bat

%build
%if %{with docs}
pushd docs
%make_build html
rm build/html/.buildinfo
# sphinx doctree cache: not documentation, and environment.pickle is not reproducible
rm -r build/doctrees
popd
%else
%pyproject_wheel
%endif

%install
%if %{with docs}
mkdir -p %{buildroot}%{_docdir}/python-mypy-doc
cp -r docs/build/html %{buildroot}%{_docdir}/python-mypy-doc/
find %{buildroot}%{_docdir}/python-mypy-doc -size 0 -delete
%fdupes %{buildroot}%{_docdir}/python-mypy-doc
%else
%pyproject_install
%python_clone -a  %{buildroot}%{_bindir}/dmypy
%python_clone -a  %{buildroot}%{_bindir}/mypy
%python_clone -a  %{buildroot}%{_bindir}/mypyc
%python_clone -a  %{buildroot}%{_bindir}/stubgen
%python_clone -a  %{buildroot}%{_bindir}/stubtest
%python_group_libalternatives mypy dmypy mypyc stubgen stubtest
# solve "W: python-doc-in-package" in 3.9, 3.10 and 3.11, but not in 3.8 (thus -f to ignore the error)
%python_expand rm -rf %{buildroot}%{$python_sitelib}/mypyc/doc
%python_expand %fdupes %{buildroot}%{$python_sitelib}
%endif

%if %{with test}
%check
%if 0%{?suse_version} >= 1699
%{python_expand # self-check with manually provided stubs for typed_ast
export PYTHONPATH=%{buildroot}%{$python_sitelib}:./mystubs
# hardcode minimum 3.10 here because pytest 9 dropped 3.9 support and mypy itself has some compatibility code for <3.11
$python -m mypy --config-file mypy_self_check.ini --python-version=3.10 -p mypy
}
%endif
unset PYTHONPATH
# cannot compile unoptimized with suse headers
export MYPYC_OPT_LEVEL=2
if [ $(getconf LONG_BIT) -ne 64 ]; then
  # gh#python/mypy#11148
  donttest+=" or testSubclassSpecialize or testMultiModuleSpecialize"
fi
# gh#python/mypy#15221
donttest+=" or testMathOps or testFloatOps"
# Requires large number of wheels to be available
donttest+=" or PEP561Suite"
# compilation errors
ignore="--ignore mypyc/test/test_run.py"
donttest+=" or test_lib_rt_c_files_compile_individually"
# https://github.com/python/mypy/issues/12634
donttest+=" or (TestExternal and test_c_unit_test)"
%pytest -n auto $ignore -k "not (testallexcept ${donttest})"
%endif

%if !%{with docs}
%pre
%python_libalternatives_reset_alternative mypy

%post
%python_install_alternative mypy dmypy mypyc stubgen stubtest

%postun
%python_uninstall_alternative mypy

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitelib}/mypy
%{python_sitelib}/mypyc
%{python_sitelib}/mypy-%{version}.dist-info
%python_alternative %{_bindir}/dmypy
%python_alternative %{_bindir}/mypy
%python_alternative %{_bindir}/mypyc
%python_alternative %{_bindir}/stubgen
%python_alternative %{_bindir}/stubtest
%else

%files -n python-mypy-doc
%license LICENSE
%{_docdir}/python-mypy-doc
%endif

%changelog
