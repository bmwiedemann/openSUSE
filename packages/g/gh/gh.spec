#
# spec file for package gh
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%define goflags "-buildmode=pie -trimpath -mod=vendor -modcacherw"
%define sname cli
Name:           gh
Version:        2.106.0
Release:        0
Summary:        The official CLI for GitHub
License:        MIT
URL:            https://cli.github.com/
Source0:        %{sname}-%{version}.tar.zst
Source1:        vendor.tar.gz
# Source-Binary-Exception: cli-*.tar.zst:cli-*/pkg/cmd/attestation/test/data/gh_2.60.1_windows_arm64.zip!bin/gh.exe -- other-platform: Windows arm64 test fixture, never run on Linux
BuildRequires:  fish
# spec-cleaner --perl would explode this into perl(Git::SVN::*) modules; git-core is a tool dep here, not a perl one
BuildRequires:  git-core
BuildRequires:  golang(API) >= 1.27
# This is needed for some tests
BuildRequires:  openssh-clients
BuildRequires:  openssh-common
BuildRequires:  timezone
BuildRequires:  zsh
BuildRequires:  zstd
Requires:       git-core

%description
Official CLI client for GitHub written in Go

%package bash-completion
Summary:        Bash Completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (gh and bash-completion)
BuildArch:      noarch

%description bash-completion
Bash command line completion support for %{name}.

%package zsh-completion
Summary:        ZSH Completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (gh and zsh)
BuildArch:      noarch

%description zsh-completion
ZSH command line completion support for %{name}.

%package fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (gh and fish)
BuildArch:      noarch

%description fish-completion
Fish command line completion support for %{name}.

%prep
%autosetup -n %{sname}-%{version} -a 1 -p1
# Upstream decided to tweak Makefile for easier cross-compiling. But the tweak
# overrides variables so we need to remove them to pass GOFLAGS.
sed -i 's/GOOS= GOARCH= GOARM= GOFLAGS= CGO_ENABLED=//g' Makefile

%build
%ifnarch ppc64le
export GOFLAGS="-buildmode=pie"
%endif
go build ./cmd/%{name}
%make_build GH_VERSION="v%{version}" bin/gh manpages

%install
bin/gh completion -s bash | install -Dm644 /dev/stdin \
       %{buildroot}%{_datadir}/bash-completion/completions/gh
bin/gh completion -s zsh  | install -Dm644 /dev/stdin \
       %{buildroot}%{_datadir}/zsh/site-functions/_gh
bin/gh completion -s fish | install -Dm644 /dev/stdin \
       %{buildroot}%{_datadir}/fish/vendor_completions.d/gh.fish

install -Dm755 bin/gh %{buildroot}%{_bindir}/gh
install -d %{buildroot}%{_mandir}/man1/
cp share/man/man1/* %{buildroot}%{_mandir}/man1

%check
# There are several failing tests on Leap 15.7 ppc64le related to:
# Test_GhEditor_Prompt_skip|Test_GhEditor_Prompt_editorAppend|Test_GhEditor_Prompt_editorTruncate
%ifnarch ppc64le
disabled_tests="TestBrowseModelProvidesVisualHierarchyInWideLayout"
GOFLAGS=%{goflags} go test -skip "${disabled_tests}" ./...
%endif

%files
%doc README.md
%license LICENSE
%{_bindir}/gh
%{_mandir}/man1/*

%files bash-completion
%{_datadir}/bash-completion/completions/gh

%files zsh-completion
%{_datadir}/zsh/site-functions/_gh

%files fish-completion
%{_datadir}/fish/vendor_completions.d/gh.fish

%changelog
