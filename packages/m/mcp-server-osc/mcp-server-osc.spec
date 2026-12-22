#
# spec file for package mcp-server-osc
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
#

%define gitname osc-mcp
Name:           mcp-server-osc
Version:        0.2.2
Release:        0
Summary:        An MCP server for working with OSC
License:        MIT
URL:            https://github.com/openSUSE/osc-mcp
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{gitname}-%{version}.tar.gz
Source1:        vendor.tar.gz
Source2:        %{name}.rpmlintrc
Patch1:         0001-Use-the-syscall-number-definitions-from-syscall-modu.patch
BuildRequires:  go >= 1.24

%description
This project aims to offer a MCP service for the openBuild service. The
Model Context Protocol (MCP) is an open-source framework designed to
standardize how artificial intelligence systems, such as large language
models (LLMs), connect and share data with external tools and data
sources.

%prep
%autosetup -a1 -n %{gitname}-%{version} -p1

%build
goversion=$(go version | sed -E 's/go version go1\.([0-9]+)(\.[0-9]+)? .*/\1/')

if test "$goversion" -ge 25; then
	export GOEXPERIMENT=nodwarf5
fi

CGO_ENABLED=0 go build 		\
	-o %{name}		\
	-mod=vendor 		\
	-buildmode=pie 		\
	osc-mcp.go

CGO_ENABLED=0 go build 		\
	-mod=vendor 		\
	-buildmode=pie 		\
	./tools/parse_log

CGO_ENABLED=0 go build 		\
	-mod=vendor 		\
	-buildmode=pie 		\
	./tools/write-report

%install
install -D -m0755 %{name} %{buildroot}%{_bindir}/%{name}
ln %{buildroot}/%{_bindir}/%{name} %{buildroot}/%{_bindir}/%{gitname}
install -D -m0755 parse_log %{buildroot}%{_bindir}/parse_log
install -D -m0755 write-report %{buildroot}%{_bindir}/write-report

%check
go test -v ./...

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_bindir}/%{gitname}
%{_bindir}/parse_log
%{_bindir}/write-report

%changelog
