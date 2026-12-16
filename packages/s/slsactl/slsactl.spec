#
# spec file for package slsactl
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


Name:           slsactl
Version:        0.1.56
Release:        0
Summary:        CLI to provide a consolidated experience in the Rancher ecosystem
License:        Apache-2.0
URL:            https://github.com/rancherlabs/slsactl
Source:         https://github.com/rancherlabs/slsactl/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
BuildRequires:  zstd
BuildRequires:  golang(API) >= 1.26

%description
The slsactl is a Command Line Interface (CLI) tool to provide a
consolidated experience while handling supply chain aspects of projects across
the Rancher ecosystem.

%prep
%autosetup -p1 -a1

%build
go build -o slsactl -mod=vendor -buildmode=pie -trimpath -ldflags "-X github.com/rancherlabs/slsactl/cmd.version=%{version}" main.go

%install
install -D slsactl %{buildroot}%{_bindir}/%{name}

%check
go test ./...

%files
%license LICENSE
%doc README.md
%{_bindir}/slsactl

%changelog

