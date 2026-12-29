#
# spec file for package python-langchain-aws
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


Name:           python-langchain-aws
Version:        1.10.2
Release:        0
Summary:        LangChain integrations for AWS
License:        MIT
URL:            https://github.com/langchain-ai/langchain-aws
Source:         https://files.pythonhosted.org/packages/source/l/langchain_aws/langchain_aws-%{version}.tar.gz
BuildRequires:  %{python_module hatchling}
BuildRequires:  %{python_module pip}
BuildRequires:  fdupes
BuildRequires:  python-rpm-macros
Requires:       python-boto3 >= 1.43.64
Requires:       python-langchain-core >= 1.9.1
Requires:       python-numpy >= 1.0.0
Requires:       python-pydantic >= 2.10.6
BuildArch:      noarch
# SECTION test requirements
BuildRequires:  %{python_module boto3 >= 1.43.64}
BuildRequires:  %{python_module langchain-anthropic}
BuildRequires:  %{python_module langchain-core >= 1.9.1}
BuildRequires:  %{python_module langgraph}
BuildRequires:  %{python_module numpy >= 1.0.0}
BuildRequires:  %{python_module pydantic >= 2.10.6}
BuildRequires:  %{python_module pytest-asyncio}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module syrupy}
# /SECTION
%python_subpackages

%description
This package contains the LangChain integrations with AWS, connecting
LangChain to AWS services such as Amazon Bedrock, SageMaker, Neptune and
Kendra.

%prep
%autosetup -p1 -n langchain_aws-%{version}
# The top-level tests/conftest.py is only used by the recorded integration
# tests; it imports python-langchain-tests (not in Factory) and would abort
# unit-test collection. Drop it so the offline unit tests can be collected.
rm tests/conftest.py

%build
%pyproject_wheel

%install
%pyproject_install
# Recompile the installed modules as hash-based bytecode so the
# timestamp-clamped .pyc do not trip python-bytecode-inconsistent-mtime.
%python_expand $python -m compileall -q -f --invalidation-mode=unchecked-hash -o 0 -o 1 -s %{buildroot} %{buildroot}%{$python_sitelib}/langchain_aws
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
# Ignored modules pull in packages not available in Factory:
# - test_standard / chat_models test_anthropic / test_bedrock_converse /
#   chat_models test_openai / chat_models test_anthropic_mantle use the
#   python-langchain-tests ChatModel unit-test bridge (test_openai also needs
#   the langchain-aws[openai] extra, which IS in Factory -- langchain-tests is
#   the blocker; test_anthropic_mantle also needs the anthropic extra);
# - middleware/test_prompt_caching and
#   middleware/test_agentcore_payments_checkout need the full
#   python-langchain meta package (and bedrock-agentcore);
# - test_vcr_config (new in 1.8.0) imports tests/conftest.py, dropped above
#   because it needs langchain_tests and vcr.
# test_versioning and TestToolNodeCompatibility now run: langchain-anthropic
# and langgraph are in Factory.
# test_bedrock_api_key_provider_* mock.patch aws-bedrock-token-generator,
# which is not packaged (openai/anthropic extra only).
%pytest tests/unit_tests --ignore tests/unit_tests/test_standard.py --ignore tests/unit_tests/chat_models/test_anthropic.py --ignore tests/unit_tests/chat_models/test_bedrock_converse.py --ignore tests/unit_tests/chat_models/test_openai.py --ignore tests/unit_tests/chat_models/test_anthropic_mantle.py --ignore tests/unit_tests/middleware/test_prompt_caching.py --ignore tests/unit_tests/middleware/test_agentcore_payments_checkout.py --ignore tests/unit_tests/test_vcr_config.py -k 'not test_bedrock_api_key_provider'

%files %{python_files}
%doc README.md
%license LICENSE
%{python_sitelib}/langchain_aws
%{python_sitelib}/langchain_aws-%{version}.dist-info

%changelog
