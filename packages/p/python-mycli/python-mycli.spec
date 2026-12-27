#
# spec file for package python-mycli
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


%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
%{?sle15_python_module_pythons}
Name:           python-mycli
Version:        2.34.0
Release:        0
Summary:        CLI for MySQL Database. With auto-completion and syntax highlighting
License:        BSD-3-Clause
URL:            https://mycli.net
Source:         https://github.com/dbcli/mycli/archive/refs/tags/v%{version}.tar.gz#/mycli-%{version}.tar.gz
BuildRequires:  %{python_module base >= 3.11}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 64.0}
BuildRequires:  %{python_module setuptools_scm >= 8}
BuildRequires:  %{python_module wheel}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
# SECTION runtime requirements for tests
BuildRequires:  %{python_module Jinja2 >= 3.1.6}
BuildRequires:  %{python_module PyMySQL >= 1.2.4}
BuildRequires:  %{python_module Pygments >= 2.21.0}
BuildRequires:  %{python_module cli-helpers >= 2.15.3}
BuildRequires:  %{python_module click >= 8.5.0}
BuildRequires:  %{python_module clickdc >= 0.1.1}
BuildRequires:  %{python_module configobj >= 5.0.9}
BuildRequires:  %{python_module cryptography >= 50.0.1}
BuildRequires:  %{python_module keyring >= 25.7.0}
BuildRequires:  %{python_module prompt_toolkit >= 3.0.53}
BuildRequires:  %{python_module pyperclip >= 1.11.0}
BuildRequires:  %{python_module rapidfuzz >= 3.14.5}
BuildRequires:  %{python_module sqlglot >= 30.3.0}
BuildRequires:  %{python_module sqlparse >= 0.6.0}
BuildRequires:  %{python_module wcwidth >= 0.9.2}
BuildRequires:  %{python_module yaspin >= 3.4.0}
# /SECTION
# SECTION test requirements
BuildRequires:  %{python_module packaging}
BuildRequires:  %{python_module pytest}
BuildRequires:  mariadb-rpm-macros
# /SECTION
# Upstream pins the latest releases; the versions below pass the test suite
Requires:       python-Jinja2 >= 3.1.6
Requires:       python-PyMySQL >= 1.2.4
Requires:       python-Pygments >= 2.21.0
Requires:       python-cli-helpers >= 2.15.3
Requires:       python-click >= 8.5.0
Requires:       python-clickdc >= 0.1.1
Requires:       python-configobj >= 5.0.9
Requires:       python-cryptography >= 50.0.1
Requires:       python-keyring >= 25.7.0
Requires:       python-prompt_toolkit >= 3.0.53
Requires:       python-pyperclip >= 1.11.0
Requires:       python-rapidfuzz >= 3.14.5
Requires:       python-sqlglot >= 30.3.0
Requires:       python-sqlparse >= 0.6.0
Requires:       python-wcwidth >= 0.9.2
Requires:       python-yaspin >= 3.4.0
%if %{with libalternatives}
BuildRequires:  alts
Requires:       alts
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif
BuildArch:      noarch
%python_subpackages

%description
CLI for MySQL Database. With auto-completion and syntax highlighting.

%prep
%autosetup -p1 -n mycli-%{version}

%build
export SETUPTOOLS_SCM_PRETEND_VERSION=%{version}
%pyproject_wheel

%install
%pyproject_install
%python_clone -a %{buildroot}%{_bindir}/mycli
%{python_expand # do not install the test suite
rm -r %{buildroot}%{$python_sitelib}/mycli_test
%fdupes %{buildroot}%{$python_sitelib}
}

%check
# these need the optional polars, altair and llm modules, which are not packaged
donttest="test_call_return_type_handles_missing_member_and_class"
donttest+=" or test_cli_commands_is_cached"
donttest+=" or test_completion_does_not_add_parenthesis_to_property"
donttest+=" or test_completion_does_not_evaluate_expression"
donttest+=" or test_completion_infers_dataframe_method_return_type"
donttest+=" or test_completion_infers_expression_and_series_namespaces"
donttest+=" or test_completion_infers_lazyframe_methods"
donttest+=" or test_completion_offers_dataframe_methods"
donttest+=" or test_completion_offers_polars_functions_in_unclosed_call"
donttest+=" or test_completion_reads_command_as_mysql"
donttest+=" or test_completion_resolves_forward_declared_polars_types"
donttest+=" or test_handle_llm_registered_aliases_without_args"
donttest+=" or test_handle_llm_wraps_context_errors"
donttest+=" or test_infer_type_handles_static_expression_forms"
donttest+=" or test_llm_command_known_subcommand"
donttest+=" or test_llm_command_question_verbose"
donttest+=" or test_llm_command_question_with_context"
donttest+=" or test_llm_command_with_c_flag"
donttest+=" or test_llm_command_with_c_flag_and_fenced_sql"
donttest+=" or test_llm_command_with_help_flag"
donttest+=" or test_llm_command_with_help_subcommand"
donttest+=" or test_llm_command_with_install_flag"
donttest+=" or test_llm_command_without_args"
donttest+=" or test_llm_command_with_prompt"
donttest+=" or test_prepare_polars_transform_compiles_expression_and_loads_polars"
donttest+=" or test_redirect_output_uses_redirecting_state"
donttest+=" or test_reload_llm_module_handles_cli_import_error"
donttest+=" or test_resolve_annotation_handles_direct_self_and_invalid_annotations"
donttest+=" or test_return_type_handles_annotation_variants"
donttest+=" or test_run_polars_transform_coerces_dictionary_to_dataframe"
donttest+=" or test_run_polars_transform_reports_invalid_dictionary"
donttest+=" or test_run_polars_transform_writes_dictionary_to_parquet"
donttest+=" or test_run_polars_transform_writes_query_to_parquet_file_metadata"
donttest+=" or test_sqlcompleter_uses_polars_completion_in_all_modes"
donttest+=" or test_transform_redirect_output_failure_does_not_leak_to_next_query"
donttest+=" or test_transform_redirect_survives_database_reconnect"
donttest+=" or test_transform_shell_redirect_writes_formatted_transformed_rows"
# these expect MySQL specific tables, warnings and error messages, MariaDB differs
donttest+=" or test_ssl_mode_on or test_ssl_mode_auto or test_ssl_mode_off"
donttest+=" or test_no_show_warnings_overrides_myclirc_setting"
donttest+=" or test_invalid_column_name"
# mycli_test is not installed, import it from the source directory
export PYTHONPATH=$PWD
export PYTEST_HOST=localhost
export PYTEST_PORT=63306
export PYTEST_USER=mycli_user
export PYTEST_PASSWORD=mycli_secret
exit_code=0
%mysql_testserver_start -u $PYTEST_USER -p $PYTEST_PASSWORD -d mycli_dummy -t 63306
# addopts would require pytest-random-order
%pytest -o addopts="" mycli_test -k "not ($donttest)" || exit_code=1
%mysql_testserver_stop
exit $exit_code

%pre
# If libalternatives is used: Removing old update-alternatives entries.
%python_libalternatives_reset_alternative mycli

%post
%python_install_alternative mycli

%postun
%python_uninstall_alternative mycli

%files %{python_files}
%doc README.md changelog.md
%license LICENSE.txt
%python_alternative %{_bindir}/mycli
%{python_sitelib}/mycli
%{python_sitelib}/mycli-%{version}.dist-info

%changelog
