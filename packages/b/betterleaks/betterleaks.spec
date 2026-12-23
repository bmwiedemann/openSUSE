#
# spec file for package betterleaks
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


Name:           betterleaks
Version:        2.0.3
Release:        0
Summary:        Find leaked secrets everywhere
License:        MIT
URL:            https://github.com/betterleaks/betterleaks
Source:         %{name}-%{version}.tar.gz
Source1:        vendor.tar.gz
BuildRequires:  golang(API) >= 1.26

%description
Betterleaks is a better secrets scanner.

Secrets leak everywhere: git repositories, CI artifacts, issue trackers,
datasets, logs, and places we haven’t thought to scan yet.

Betterleaks is designed to find them. Its highly configurable detection and
filtering engine goes beyond regex and entropy to reduce false positives,
analyze findings in context, and validate whether exposed credentials are still
live.

It’s blazingly fast, small, portable, and easy to embed in developer workflows,
CI pipelines, security products, and AI agents.

%prep
%autosetup -a 1

%build
go build \
   -mod=vendor \
   -buildmode=pie \
   -ldflags="-X=github.com/betterleaks/betterleaks/v2/version.Version=v%{version}" \
   -o bin/%{name}

%install
install -D -m 0755 bin/%{name} %{buildroot}/%{_bindir}/%{name}

%check
%{buildroot}/%{_bindir}/%{name} --version | grep v%{version}

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}

%changelog
