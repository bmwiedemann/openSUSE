#
# spec file for package gardenlogin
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


Name:           gardenlogin
Version:        0.12.0
Release:        0
Summary:        Kubernetes client credential plugin for Gardener clusters
License:        Apache-2.0 AND CC-BY-4.0
URL:            https://github.com/gardener/gardenlogin
Source0:        %{name}-%{version}.tar.gz
Source1:        vendor.tar.gz
BuildRequires:  bash-completion
BuildRequires:  fish
BuildRequires:  go >= 1.27.4
BuildRequires:  zsh

%description
gardenlogin is a client-go credential (exec) plugin for Gardener Shoot
clusters. It fetches short-lived client certificates for Kubernetes API
authentication and integrates with kubectl via the kubectl-gardenlogin symlink.

%package -n %{name}-bash-completion
Summary:        Bash completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description -n %{name}-bash-completion
Bash command-line completion support for %{name}.

%package -n %{name}-fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description -n %{name}-fish-completion
Fish command-line completion support for %{name}.

%package -n %{name}-zsh-completion
Summary:        Zsh completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description -n %{name}-zsh-completion
Zsh command-line completion support for %{name}.

%prep
%autosetup -p 1 -a 1

%build
export CGO_ENABLED=0
COMMIT_HASH="$(sed -n 's/commit: \(.*\)/\1/p' %{_sourcedir}/%{name}.obsinfo)"
MAJOR_VERSION="$(echo '%{version}' | cut -d. -f1)"
MINOR_VERSION="$(echo '%{version}' | cut -d. -f2)"
BUILD_DATE="$(date -u -d "@${SOURCE_DATE_EPOCH:-$(date +%s)}" '+%Y-%m-%dT%H:%M:%SZ')"

LD_FLAGS=""
for PKG in k8s.io/component-base k8s.io/client-go/pkg; do
  LD_FLAGS="${LD_FLAGS} \
    -X ${PKG}/version.gitMajor=${MAJOR_VERSION} \
    -X ${PKG}/version.gitMinor=${MINOR_VERSION} \
    -X ${PKG}/version.gitVersion=v%{version} \
    -X ${PKG}/version.gitTreeState=clean \
    -X ${PKG}/version.gitCommit=${COMMIT_HASH} \
    -X ${PKG}/version.buildDate=${BUILD_DATE} \
    -X ${PKG}/version/verflag.programName=%{name}"
done

go build -trimpath \
  -mod=vendor \
  -buildmode=pie \
  -ldflags="${LD_FLAGS}" \
  -o bin/%{name} main.go

%install
install -D -m 0755 bin/%{name} %{buildroot}%{_bindir}/%{name}
ln -s %{name} %{buildroot}%{_bindir}/kubectl-%{name}

mkdir -p %{buildroot}%{_datarootdir}/bash-completion/completions
./bin/%{name} completion bash > %{buildroot}%{_datarootdir}/bash-completion/completions/%{name}

mkdir -p %{buildroot}%{_datarootdir}/fish/vendor_completions.d
./bin/%{name} completion fish > %{buildroot}%{_datarootdir}/fish/vendor_completions.d/%{name}.fish

mkdir -p %{buildroot}%{_datarootdir}/zsh/site-functions
./bin/%{name} completion zsh > %{buildroot}%{_datarootdir}/zsh/site-functions/_%{name}

%check
export CGO_ENABLED=0
go test -mod=vendor ./...

%files
%license LICENSE LICENSES/CC-BY-4.0.txt
%doc README.md
%{_bindir}/%{name}
%{_bindir}/kubectl-%{name}

%files -n %{name}-bash-completion
%{_datarootdir}/bash-completion/completions/%{name}

%files -n %{name}-fish-completion
%{_datarootdir}/fish/vendor_completions.d/%{name}.fish

%files -n %{name}-zsh-completion
%{_datarootdir}/zsh/site-functions/_%{name}

%changelog
