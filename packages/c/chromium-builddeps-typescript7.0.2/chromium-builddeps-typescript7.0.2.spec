#
# spec file for package chromium-builddeps-typescript7.0.2
#
# Copyright (c) 2025 SUSE LLC and contributors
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

%define typescript_version 7.0.2

Name:           chromium-builddeps-typescript7.0.2
Version:        7.0.2
Release:        0
Summary:        TypeScript For Chromium Builds
License:        Apache-2.0
URL:            https://github.com/microsoft/typescript-go
Source0:        TypeScript-%{typescript_version}.tar.gz
Source1:        TypeScript-%{typescript_version}-vendor.tar.gz
Patch0:         typescript_native_preview.patch
BuildRequires:  golang(API)
BuildRequires:  golang-packaging

%description
typescript patched and used for chromium builds

%prep
%setup -q -n TypeScript-%{version}/tsc -a 1
tar xfp %{S:1}
pushd internal/bundled/libs
%patch -p2 -P0
popd

%build
%{goprep} github.com/microsoft/typescript-go
%{gobuild} -mod=vendor ./cmd/tsgo

%install
mkdir -p %buildroot/usr/lib64/chromium-build/typescript
install -m 0755 %{_builddir}/go/bin/tsgo %buildroot/usr/lib64/chromium-build/typescript

%files
%doc README.md
%license LICENSE
%dir %{_prefix}/lib64/chromium-build
%{_prefix}/lib64/chromium-build/typescript

%changelog
