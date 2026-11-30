#
# spec file for package chronytop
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


Name:           chronytop
Version:        0.7.0
Release:        0
Summary:        TUI for chrony NTP time server monitoring
License:        MIT
URL:            https://github.com/geerlingguy/chronytop
Source0:        https://github.com/geerlingguy/chronytop/archive/refs/tags/v%{version}.tar.gz
BuildRequires:  chrony
BuildRequires:  gcc
BuildRequires:  golang(API) >= 1.24
Recommends:     chrony

%description
chronytop is a terminal user interface for monitoring a chrony NTP time
server, in the style of btop. It graphs NTP requests per second and shows
server counters, the clients chrony is rate limiting the most, sources,
tracking, bandwidth, and CPU and memory use (including chronyd's).

Panels resize with the terminal and can be shown or hidden. chronytop talks
to chronyd directly over its Unix command socket, or over UDP with -host,
so chronyc is not needed.

%prep
%autosetup -n %{name}-%{version}

%build
%ifnarch ppc64
export GOFLAGS="-buildmode=pie"
%endif
go build -trimpath -ldflags "-X main.version=%{version} -X main.defaultSocket=/run/chrony/chronyd.sock" -o chronytop .

%install
install -D -m 0755 chronytop %{buildroot}%{_bindir}/chronytop

%check
export CHRONYTOP_TEST_CHRONYD=%{_sbindir}/chronyd
go test ./...

%files
%license LICENSE
%doc README.md
%{_bindir}/chronytop

%changelog
