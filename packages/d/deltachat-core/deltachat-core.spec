#
# spec file for package deltachat-core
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

Name:           deltachat-core
Version:        2.69.0
Release:        0
Summary:        DeltaChat core components (metapackage)
License:        MPL-2.0
URL:            https://github.com/chatmail/core/tree/main/deltachat-rpc-server
Source0:        https://codeload.github.com/chatmail/core/tar.gz/refs/tags/v%{version}#/core-%{version}.tar.gz
Source1:        vendor.tar.zst
BuildRequires:  binutils
BuildRequires:  cargo-packaging
BuildRequires:  rust >= 1.74
Requires:       deltachat-repl = %{version}
Requires:       deltachat-rpc-server = %{version}
Requires:       python3-deltachat_rpc_client = %{version}

%description
Metapackage that pulls in all DeltaChat core components built from
this source: the JSON-RPC server and the Python RPC client.

%package -n deltachat-rpc-server
Summary:        DeltaChat JSON-RPC server

%description -n deltachat-rpc-server
A JSON-RPC 2.0 interface to DeltaChat over standard I/O.

%package -n deltachat-repl
Summary:        DeltaChat standalone repl

%description -n deltachat-repl
A repl interface to DeltaChat.

%prep
%autosetup -a1 -n core-%{version}

%build
%{cargo_build} --package deltachat-rpc-server --package deltachat-repl

%install
mkdir -p "%{buildroot}%{_bindir}"
install -D -m 0755 target/release/deltachat-rpc-server %{buildroot}%{_bindir}/deltachat-rpc-server
install -D -m 0755 target/release/deltachat-repl %{buildroot}%{_bindir}/deltachat-repl

%files -n deltachat-rpc-server
%license LICENSE
%doc deltachat-rpc-server/README.md
%{_bindir}/deltachat-rpc-server

%files -n deltachat-repl
%license LICENSE
%{_bindir}/deltachat-repl

%changelog
