#
# spec file for package chromium-builddeps-esbuild0.28.2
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

%define esbuild_version 0.28.2
Name:           chromium-builddeps-esbuild0.28.2
Version:        0.28.2
Release:        0
Summary:        Esbuild For Chromium Builds
License:        MIT
URL:            https://esbuild.github.io
Source0:        https://github.com/evanw/esbuild/archive/v%{version}.tar.gz#/esbuild-%{version}.tar.gz
Source1:        esbuild-%{esbuild_version}-vendor.tar.gz

BuildRequires:  golang(API)
BuildRequires:  golang-packaging

%description
esbuild version matching for chromium builds

%prep
%setup -q -n esbuild-%{version} -b 1

%build
%goprep github.com/evanw/esbuild
%gobuild -mod=vendor ./cmd/esbuild

%install
mkdir -p %buildroot/usr/lib64/chromium-build/esbuild
install -m 0755 %{_builddir}/go/bin/esbuild %buildroot/usr/lib64/chromium-build/esbuild


%files
%doc README.md
%license LICENSE.md
%dir %{_prefix}/lib64/chromium-build
%dir %{_prefix}/lib64/chromium-build/esbuild
%{_prefix}/lib64/chromium-build/esbuild/esbuild

%changelog
