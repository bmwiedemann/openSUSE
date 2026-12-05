#
# spec file for package python-modelscope-hub
#
# Copyright (c) 2026 SUSE LLC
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


%bcond_without libalternatives
%{?sle15_python_module_pythons}
Name:           python-modelscope-hub
Version:        0.7.3
Release:        0
Summary:        Official Python client for ModelScope Hub
License:        Apache-2.0
URL:            https://github.com/modelscope/modelscope_hub
Source:         https://files.pythonhosted.org/packages/source/m/modelscope_hub/modelscope_hub-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module cryptography >= 41}
BuildRequires:  %{python_module filelock >= 3.9}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pytest >= 7.0}
BuildRequires:  %{python_module requests >= 2.28}
BuildRequires:  %{python_module responses >= 0.20}
BuildRequires:  %{python_module setuptools >= 68.0}
BuildRequires:  %{python_module tqdm >= 4.64.0}
BuildRequires:  %{python_module urllib3 >= 1.26}
BuildRequires:  %{python_module wheel}
BuildRequires:  alts
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
BuildRequires:  timezone
Requires:       alts
Requires:       python-cryptography >= 41
Requires:       python-filelock >= 3.9
Requires:       python-requests >= 2.28
Requires:       python-tqdm >= 4.64.0
Requires:       python-urllib3 >= 1.26
BuildArch:      noarch
%python_subpackages

%description
Python SDK and CLI to download, upload and manage models, datasets,
Studio spaces, skills and MCP servers on ModelScope Hub. Provides a
HubApi class and the modelscope, ms, modelscope-hub and ms-hub
commands.

%prep
%autosetup -p1 -n modelscope_hub-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
# python-modelscope 1.40.0 dropped modelscope/ms; this package owns all
# four console scripts (modelscope, ms, modelscope-hub, ms-hub).
%python_clone -a %{buildroot}%{_bindir}/modelscope
%python_clone -a %{buildroot}%{_bindir}/ms
%python_clone -a %{buildroot}%{_bindir}/modelscope-hub
%python_clone -a %{buildroot}%{_bindir}/ms-hub
%python_group_libalternatives modelscope
%python_group_libalternatives ms
%python_group_libalternatives modelscope-hub
%python_group_libalternatives ms-hub
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# 0.5.1 tests import the `tests` package (test_download_report needs
# tests.test_download_integrity), but the sdist ships tests/ without
# __init__.py and pytest never puts the source root on sys.path --
# export it (pytest prepends $PYTHONPATH) so the suite collects. The
# 37 rescued report tests pass offline (localhost fixtures, no
# remote marks).
export PYTHONPATH=.
# Offline mock-mode tests (HTTP mocked with responses). Skip @remote
# tests that need live Hub credentials.
# The six test_openapi_coverage spec-drift guards read
# tests/data/openapi.json, which the sdist does not ship; the rest of
# that module checks the registry->method binding and still runs.
# test_log_execution_records_the_build_before_import asserts on
# caplog.text, but utils/logger.py sets propagate = False on the
# package logger, so nothing reaches pytest's root handler once any
# earlier test has initialised it. The line IS emitted (it shows in
# captured stderr) -- the assertion is order-dependent upstream, not a
# defect here. Drop this deselect once upstream makes it order-safe.
# Ignore (not deselect -- the module never collects):
# tests/test_download_corruption.py needs
# tests/download_corruption_harness.py, present in upstream git but
# missing from the sdist, so its import fails however it is invoked.
# 0.7.2 kernels ref tests and the 0.7.3 repo_info test miss the
# _require_hf skip guard and need the optional huggingface_hub/kernels
# stack, unavailable in the offline build.
%pytest -m "not remote" --ignore tests/test_download_corruption.py --deselect tests/test_agent_plugin.py::test_log_execution_records_the_build_before_import --deselect tests/test_openapi_coverage.py::test_every_covered_operation_is_registered --deselect tests/test_openapi_coverage.py::test_registry_has_no_unknown_operations --deselect tests/test_openapi_coverage.py::test_registry_does_not_claim_deferred_tags --deselect tests/test_openapi_coverage.py::test_every_tag_is_accounted_for --deselect tests/test_openapi_coverage.py::test_spec_is_the_expected_document --deselect tests/test_openapi_coverage.py::test_covered_tags_account_for_every_registered_entry --deselect tests/test_kernels.py::test_list_repo_refs_uses_real_commit_when_exposed --deselect tests/test_kernels.py::test_list_repo_refs_synthetic_v1_inherits_master_commit --deselect tests/test_kernels.py::test_repo_info_resolves_revision_to_commit
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} $python -B -c "import modelscope_hub"
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} %{buildroot}%{_bindir}/modelscope-%{$python_bin_suffix} --help
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} %{buildroot}%{_bindir}/ms-hub-%{$python_bin_suffix} --help

%pre
%python_libalternatives_reset_alternative modelscope
%python_libalternatives_reset_alternative ms
%python_libalternatives_reset_alternative modelscope-hub
%python_libalternatives_reset_alternative ms-hub

%files %{python_files}
%license LICENSE
%doc README.md
%python_alternative %{_bindir}/modelscope
%python_alternative %{_bindir}/ms
%python_alternative %{_bindir}/modelscope-hub
%python_alternative %{_bindir}/ms-hub
%{python_sitelib}/modelscope_hub
%{python_sitelib}/modelscope_hub-%{version}.dist-info

%changelog
