#
# spec file for package mcp-server-susedoc
#
# Copyright (c) 2026 SUSE LLC and contributors
#
# All modifications and additions to the file contributed by third parties
# remain the property of their copyright owners, unless otherwise agreed
# upon. The license for modifications and additions to the file is the
# same license as for the pristine package itself (unless the license
# for the pristine package is not an Open Source License, in which case
# the license is the MIT License). An "Open Source License" is a
# license that conforms to the Open Source Definition (Version 1.9)
# published by the Open Source Initiative.

# Please submit bugfixes or comments via https://bugs.opensuse.org/
#


Name:           mcp-server-susedoc
Version:        0.1.7
Release:        0
Summary:        MCP server for openSUSE and SUSE documentation
License:        MIT
URL:            https://github.com/openSUSE/mcp-server-susedoc
Source0:        %{url}/releases/download/v%{version}/%{name}-%{version}.tar.gz
Source1:        vendor.tar.gz
BuildRequires:  golang(API) >= 1.27
BuildRequires:  golang-packaging

%description
An MCP (Model Context Protocol) server which reads openSUSE and SUSE
documentation written in DocBook, AsciiDoc, Markdown or plain text and
presents it to an LLM. It offers tools to list and read documents, to find
where a shell command is mentioned and to look up the definition of a term.
A small web interface wrapping the same functions is included.

%package testdoc
Summary:        Package for testing mcp-server-susedoc, not for installation
Requires:       %{name} = %{version}
Requires:       curl
Requires:       jq
Requires:       bats
Requires:       gawk
Requires:       curl

%description testdoc
DO NOT INSTALL
ONLY USED FOR INTERNAL TESTING
Run tests with:
MCP_SERVER_BIN=mcp-server-susedoc bats %{_docdir}/%{name}/tests/

%prep
%autosetup -p1 -a1 -n %{name}-%{version}

%build
go build \
   -mod=vendor \
   -buildmode=pie \
   -trimpath \
    -ldflags "-X mcp-server-susedoc/internal/mcpserver.Version=%{version}-patched" \
    -o bin/%{name} ./cmd/%{name}
# export the markdown reference used by the -testdoc subpackage
./bin/%{name} -d ./reference/ -export export

%install
install -D -m 0755 bin/%{name} %{buildroot}%{_bindir}/%{name}
# directory where documentation packages drop their exported documents
install -d -m 0755 %{buildroot}%{_docdir}/%{name}.d
# install the exported documents of the -testdoc subpackage
mkdir -p %{buildroot}%{_docdir}/%{name}.d/testdoc
cp -a export/* %{buildroot}%{_docdir}/%{name}.d/testdoc
# also include the bats tests
install -d -m 0755 %{buildroot}%{_docdir}/%{name}
cp -r tests %{buildroot}%{_docdir}/%{name}

%check
go test -mod=vendor ./...
# the dump must load with the packaged server
./bin/%{name} -import %{buildroot}%{_docdir}/%{name}.d/testdoc -json > /dev/null

%files
%doc README.md
%{_bindir}/%{name}
%dir %{_docdir}/%{name}.d

%files testdoc
%{_docdir}/%{name}.d/testdoc
%{_docdir}/%{name}/tests

%changelog
