#
# spec file for package molecule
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
%if 0%{?suse_version} < 1550
# Leap15, SLES15
%if %pythons == "python310"
%define ansible_python python310
%define ansible_python_executable python3.10
%define ansible_python_sitelib %python310_sitelib
%endif
%if %pythons == "python311"
%define ansible_python python311
%define ansible_python_executable python3.11
%define ansible_python_sitelib %python311_sitelib
%endif
%else
# Tumbleweed
%define pythons python3
%define ansible_python python3
%define ansible_python_executable python3
%define ansible_python_sitelib %python3_sitelib
%endif

%bcond_without test
Name:           molecule
Version:        26.10.0
Release:        0
Summary:        Aids in the development and testing of Ansible roles
License:        MIT
URL:            https://github.com/ansible/molecule
Source:         https://files.pythonhosted.org/packages/source/m/molecule/molecule-%{version}.tar.gz
BuildRequires:  python-rpm-macros
BuildRequires:  %{ansible_python}-pip
BuildRequires:  %{ansible_python}-setuptools
BuildRequires:  %{ansible_python}-setuptools_scm >= 7.0.5
BuildRequires:  %{ansible_python}-wheel
%if %{with test}
BuildRequires:  git-core
BuildRequires:  ansible-lint >= 6.12.1
BuildRequires:  ansible-navigator >= 25.8.0
BuildRequires:  %{ansible_python}-ansi2html >= 1.8.0
BuildRequires:  %{ansible_python}-coverage >= 7.0.3
BuildRequires:  %{ansible_python}-filelock >= 3.9.0
BuildRequires:  (%{ansible_python}-pexpect >= 4.9.0 with %{ansible_python}-pexpect < 5)
BuildRequires:  %{ansible_python}-pytest >= 8.3.5
BuildRequires:  %{ansible_python}-pytest-instafail >= 0.5.0
BuildRequires:  %{ansible_python}-pytest-mock >= 3.10.0
BuildRequires:  %{ansible_python}-pytest-plus >= 0.7.0
BuildRequires:  %{ansible_python}-pytest-xdist >= 3.6.1
BuildRequires:  %{ansible_python}-yamllint
%endif
# add runtime dependencies of molecule as BuildRequires
# https://github.com/ansible/molecule/blob/main/.config/requirements.in
BuildRequires:  %{ansible_python}-base >= 3.10
BuildRequires:  ansible-core >= 2.18.0
BuildRequires:  %{ansible_python}-ansible-compat >= 25.1.4
BuildRequires:  %{ansible_python}-bracex
BuildRequires:  (%{ansible_python}-click >= 8.0 with %{ansible_python}-click < 9)
BuildRequires:  %{ansible_python}-enrich >= 1.2.7
BuildRequires:  %{ansible_python}-jsonschema >= 4.9.1
BuildRequires:  %{ansible_python}-Jinja2 >= 2.11.3
BuildRequires:  %{ansible_python}-packaging >= 23.2
BuildRequires:  (%{ansible_python}-pluggy >= 0.7.1 with %{ansible_python}-pluggy < 2.0)
BuildRequires:  %{ansible_python}-PyYAML >= 5.1
BuildRequires:  %{ansible_python}-rich >= 9.5.1
BuildRequires:  %{ansible_python}-wcmatch >= 8.1.2
BuildRequires:  fdupes
# https://github.com/ansible/molecule/blob/main/.config/requirements.in
Requires:       %{ansible_python}-base >= 3.10
Requires:       %{ansible_python}-ansible-compat >= 25.1.4
Requires:       ansible-core >= 2.18.0
Requires:       (%{ansible_python}-click >= 8.0 with %{ansible_python}-click < 9)
Requires:       %{ansible_python}-enrich >= 1.2.7
Requires:       %{ansible_python}-jsonschema >= 4.9.1
Requires:       %{ansible_python}-Jinja2 >= 2.11.3
Requires:       %{ansible_python}-packaging >= 23.2
Requires:       (%{ansible_python}-pluggy >= 0.7.1 with %{ansible_python}-pluggy < 2.0)
Requires:       %{ansible_python}-PyYAML >= 5.1
Requires:       %{ansible_python}-rich >= 9.5.1
Requires:       %{ansible_python}-wcmatch >= 8.1.2
BuildArch:      noarch

%description
Molecule project is designed to aid in the development and testing of
Ansible roles.

Molecule provides support for testing with multiple instances, operating
systems and distributions, virtualization providers, test frameworks and
testing scenarios.

%prep
%autosetup -p 1 -n molecule-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%fdupes %{buildroot}%{ansible_python_sitelib}

%check
%if %{with test}
export PATH="%{buildroot}%{_bindir}:$PATH"
sed -i '/^addopts/s/ --color=yes//' pyproject.toml
# [tool.pytest] is read only by pytest >= 9; [tool.pytest.ini_options] works with 8 and 9
sed -i 's/^\[tool\.pytest\]$/[tool.pytest.ini_options]/' pyproject.toml

rm -f tests/integration/test_command.py

IGNORED_CHECKS="test_podman"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_dependency"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_init_role[delegated]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_init_scenario[delegated]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_docker"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_molecule_schema"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_sample_collection"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_with_and_without_gitignore[test_w_gitignore]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_execute_cmdline_scenarios"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_execute_cmdline_scenarios_prune"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_execute_cmdline_scenarios_no_prune"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_execute_cmdline_scenarios_exit_destroy"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_execute_cmdline_scenarios_exit_nodestroy"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_ansible_connection_options_when_managed[_driver_managed_section_data]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[check-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[cleanup-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[converge-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[create-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[destroy-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[prepare-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[syntax-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[side-effect-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[test-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command[verify-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_idempotence[0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_init_scenario"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_list_with_format_plain"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_with_backend_as_ansible_navigator"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_with_missing_platform_name[instance-False-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_with_missing_platform_name[gonzo-True-0]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_role_name_check_one"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_scenario_execute"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_get_modules_directories_default"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_get_filter_plugins_directories_default"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_absolute_path_for"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_converge_property"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_get_playbook"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_get_configs"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_playbooks_converge_property"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_get_ansible_playbook_with_driver_key_when_playbook_key_missing[_provisioner_driver_playbook_key_missing_section_data]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_command_report"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_verify_configs_raises_with_no_configs"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_true_config_true_expect_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_true_config_false_expect_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_true_config_missing_expect_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_false_config_true_expect_false]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_false_config_false_expect_false]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_false_config_missing_expect_false]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_none_config_true_expect_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_none_config_false_expect_false]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_cli_overrides_comprehensive[cli_none_config_missing_expect_false]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_true_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_false_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_1_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_0_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_yes_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_no_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_True_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_both_FALSE_no_cli]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_false_cli_report_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_false_cli_borders_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[env_false_cli_both_true]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_apply_env_overrides_comprehensive[no_env_no_cli_defaults]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[cli_overrides_both_env_vars]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[cli_overrides_report_env_borders_remains]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[cli_overrides_borders_env_report_remains]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[env_mixed_truthy_formats]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[env_mixed_falsy_formats]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[env_on_off_formats]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[env_report_only]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[env_borders_only]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_env_var_cli_precedence[no_env_cli_report_only]"
IGNORED_CHECKS="${IGNORED_CHECKS} or test_collection_directory_property"
# expects parallel workers: with --workers cpus-1 a 2-CPU build host runs sequentially
IGNORED_CHECKS="${IGNORED_CHECKS} or test_workers_fail_fast"

%pytest -k "not (${IGNORED_CHECKS})" -W ignore:'There is no current event loop'
%endif

%files
%license LICENSE
%{ansible_python_sitelib}/*
%{_bindir}/molecule

%changelog
