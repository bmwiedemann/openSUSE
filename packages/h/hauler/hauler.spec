#
# spec file for package hauler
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


Name:           hauler
Version:        2.2.0
%global git_commit fa8ba05884e5e798eec4bba0b704f0adfde1534d
Release:        0
Summary:        Airgap Swiss Army Knife
License:        Apache-2.0
Group:          System/Management
URL:            https://github.com/hauler-dev/hauler
Source:         hauler-%{version}.tar.zst
Source1:        vendor.tar.zst
ExclusiveArch:  x86_64 aarch64
BuildRequires:  cosign
BuildRequires:  git-core
BuildRequires:  golang-packaging
BuildRequires:  zstd
BuildRequires:  golang(API) = 1.27

%description
Rancher Government Hauler simplifies the airgap experience without requiring
users to adopt a specific workflow. Hauler simplifies the airgapping process
by representing assets (images, charts, files, etc.) as content and
collections to allow users to easily fetch, store, package, and distribute
these assets with declarative manifests or through the command line.

Hauler does this by storing contents and collections as OCI Artifacts and
allows users to serve contents and collections with an embedded registry and
fileserver. Additionally, Hauler has the ability to store and inspect various
non-image OCI Artifacts.

%prep
%autosetup -p1 -a1
if test -f testdata/haul.tar.zst; then echo "should not be there"; exit 1; fi

%build
export CGO_ENABLED=1
mkdir -p cmd/hauler/binaries/
%ifarch aarch64
cp -p %{_bindir}/cosign cmd/hauler/binaries/cosign-linux-arm64
%endif
%ifarch x86_64
cp -p %{_bindir}/cosign cmd/hauler/binaries/cosign-linux-amd64
%endif
# s -w -X {{ .Env.vpkg }}.gitVersion={{ .Version }} -X {{ .Env.vpkg }}.gitCommit={{ .ShortCommit }} -X {{ .Env.vpkg }}.gitTreeState={{if .IsGitDirty}}dirty{{else}}clean{{end}} -X {{ .Env.vpkg }}.buildDate={{ .Date }}

go build -o hauler -mod=vendor -buildmode=pie -trimpath -ldflags "-s -w -X hauler.dev/go/hauler/v2/internal/version.gitVersion=%{version} \
    -X hauler.dev/go/hauler/v2/internal/version.gitCommit=%{git_commit} \
    -X hauler.dev/go/hauler/v2/internal/version.gitTreeState=clean" cmd/hauler/main.go

%install
install -D -m 755 hauler %{buildroot}/%{_bindir}/%{name}

%check
# TestNewChart/should_fetch_a_remote_chart needs network access (charts.jetstack.io)
# TestLoadCmd_RemotePresigned_NoLogLeak needs testdata/haul.tar.zst, which is removed in %%prep
# TestUnarchiveLayoutTo*, TestLoadCmd_LocalFile and TestLoadCmd_RemoteArchive fail in the build environment (likely missing testdata/haul.tar.zst)
go test -skip 'TestNewChart/should_fetch_a_remote_chart|TestLoadCmd_RemotePresigned_NoLogLeak|TestUnarchiveLayoutTo|TestLoadCmd_LocalFile|TestLoadCmd_RemoteArchive' ./...

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}

%changelog
