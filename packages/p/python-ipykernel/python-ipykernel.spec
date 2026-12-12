#
# spec file for package python-ipykernel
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


%{?sle15_python_module_pythons}
Name:           python-ipykernel
Version:        7.4.0
Release:        0
Summary:        IPython Kernel for Jupyter
License:        BSD-3-Clause
URL:            https://github.com/ipython/ipykernel
Source:         https://files.pythonhosted.org/packages/source/i/ipykernel/ipykernel-%{version}.tar.gz
# PATCH-FIX-OPENSUSE Support Python 3.15, at least in the testsuite
Patch0:         support-python-315.patch
Provides:       python-jupyter_ipykernel = %{version}
Obsoletes:      python-jupyter_ipykernel < %{version}
Provides:       %{python_module ipykernel-doc = %{version}}
Obsoletes:      %{python_module ipykernel-doc < %{version}}
Provides:       %{python_module jupyter_ipykernel-doc = %{version}}
Obsoletes:      %{python_module jupyter_ipykernel-doc < %{version}}
Provides:       %{python_module jupyter-ipykernel-doc = %{version}}
Obsoletes:      %{python_module jupyter-ipykernel-doc < %{version}}
%if %{suse_version} < 1600
# python311-ipykernel and python3-ipykernel cannot both provide the kernelspec
Conflicts:      python3-ipykernel
%endif
BuildArch:      noarch
# SECTION build-system
BuildRequires:  %{python_module base >= 3.11}
BuildRequires:  %{python_module hatchling >= 1.22}
# build system is > 6, but dep is > 8.9
BuildRequires:  %{python_module jupyter-client >= 8.9.0}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  jupyter-jupyter_core-filesystem
BuildRequires:  python-rpm-macros
# /SECTION
# SECTION dependencies
BuildRequires:  %{python_module comm >= 0.1.1}
BuildRequires:  %{python_module debugpy >= 1.6.5}
BuildRequires:  %{python_module ipython >= 7.23.1}
BuildRequires:  %{python_module matplotlib-inline >= 0.1}
BuildRequires:  %{python_module nest-asyncio2 >= 1.7.0}
BuildRequires:  %{python_module packaging}
BuildRequires:  %{python_module pyzmq >= 25}
BuildRequires:  %{python_module tornado >= 6.5.7}
BuildRequires:  %{python_module traitlets >= 5.4.0}
BuildRequires:  %{python_module jupyter-core >= 6.1 or (%python-jupyter-core >= 5.1 with %python-jupyter-core < 6.0)}
Requires:       jupyter-jupyter-client >= 6.1.12
Requires:       python-comm >= 0.1.1
Requires:       python-debugpy >= 1.6.5
Requires:       python-ipython >= 7.23.1
Requires:       python-jupyter-client >= 8.0.0
Requires:       python-matplotlib-inline >= 0.1
Requires:       python-nest-asyncio2 >= 1.7.0
Requires:       python-packaging
Requires:       python-pyzmq >= 25
Requires:       python-tornado >= 6.5.7
Requires:       python-traitlets >= 5.4.0
Requires:       (python-jupyter-core >= 6.1 or (python-jupyter-core >= 5.1 with python-jupyter-core < 6.0))
# /SECTION
# SECTION test requirements
BuildRequires:  %{python_module flaky}
BuildRequires:  %{python_module matplotlib}
BuildRequires:  %{python_module psutil >= 5.7}
BuildRequires:  %{python_module pytest >= 7.0}
BuildRequires:  %{python_module pytest-asyncio >= 0.23.5}
# tests expect this
BuildRequires:  %{python_module pytest-cov}
BuildRequires:  %{python_module pytest-timeout}
# we don't want ipyparallel and its dependencies in Ring1, see below
#BuildRequires:  #{python_module ipyparallel}
# /SECTION
%if "%{python_flavor}" == "%{primary_python}"
Provides:       jupyter-ipykernel = %{version}-%{release}
Obsoletes:      jupyter-ipykernel < %{version}-%{release}
%endif
%python_subpackages

%description
This package provides the IPython kernel for Jupyter.

%prep
%autosetup -p1 -n ipykernel-%{version}
sed -i -e 's/, "--color=yes"//' pyproject.toml

%build
%pyproject_wheel

%install
%pyproject_install

%{python_expand # install kernelspecs for each flavor
PYTHONPATH=%{buildroot}%{$python_sitelib}
$python -m ipykernel install \
    --prefix=%{buildroot}%{_prefix} \
    --name python%{$python_bin_suffix} \
    --display-name 'Python %{$python_bin_suffix} (ipykernel)'
}
%python_expand %fdupes %{buildroot}%{$python_sitelib}
%fdupes  %{buildroot}%{_jupyter_kernel_dir}

%check
# fails in obs setups
ignoretests="--ignore tests/test_debugger.py"
# flaky obs timeouts
donttest="test_init_ipc_socket"
# we don't want ipyparallel and its dependencies in Ring1
ignoretests="$ignoretests --ignore tests/test_pickleutil.py"
donttest="$donttest or test_do_apply"
# not testable in headless
donttest="$donttest or (test_matplotlib_gui and tk)"
%python_flavored_alternatives
export PYTHONDONTWRITEBYTECODE=1
%{python_expand #
export PYTHONPATH=%{buildroot}%{$python_sitelib}
# install single kernelspecs for each flavor, so that it is taken by default
mkdir testjupyter-%{$python_bin_suffix}
export JUPYTER_DATA_DIR=$PWD/testjupyter-%{$python_bin_suffix}
$python -m ipykernel install \
    --prefix=$JUPYTER_DATA_DIR \
    --name python%{$python_bin_suffix} \
    --display-name 'Python %{$python_bin_suffix} (ipykernel)'
$python -m pytest -v -k "not ($donttest)" $ignoretests
}

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitelib}/ipykernel
%{python_sitelib}/ipykernel_launcher.py
%{python_sitelib}/ipykernel-%{version}*-info
%pycache_only %{python_sitelib}/__pycache__/ipykernel_launcher*.pyc
# /usr/share/jupyter//kernels/
%{_jupyter_kernel_dir}/python%{python_bin_suffix}
%if "%{python_flavor}" == "%{primary_python}" || 0%{?suse_version} < 1600
%{_jupyter_kernel_dir}/python3
%endif

%changelog
