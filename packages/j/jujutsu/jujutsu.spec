#
# spec file for package jujutsu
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


%define binary_name jj
Name:           jujutsu
Version:        0.48.0
Release:        0
Summary:        Git-compatible DVCS that is both simple and powerful
License:        Apache-2.0 AND MIT AND MPL-2.0 AND Unicode-3.0 AND Zlib
URL:            https://github.com/jj-vcs/jj
Source0:        %{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
BuildRequires:  bash-completion
BuildRequires:  cargo >= 1.97.1
BuildRequires:  cargo-packaging
BuildRequires:  fish
# git-core provides the git binary used by tests, not perl modules
BuildRequires:  git-core
BuildRequires:  gnupg
BuildRequires:  gpgme
BuildRequires:  openssh-common
BuildRequires:  zsh
# serde_bser fails to compile on s390x
# error[E0599]: no method named `put_f64_be` found for struct `Vec<u8>` in the current scope
#
# armv7l
# rustc-LLVM ERROR: out of memory
#
# i586
# rustc-LLVM ERROR: out of memory
ExcludeArch:    i586 s390x armv7hl armv7l armv7l:armv6l:armv5tel armv6hl

%description
Jujutsu is a Git-compatible DVCS. It combines features from Git (data model,
speed), Mercurial (anonymous branching, simple CLI free from "the index",
revsets, powerful history-rewriting), and Pijul/Darcs (first-class conflicts),
with features not found in most of them (working-copy-as-a-commit, undo
functionality, automatic rebase, safe replication via rsync, Dropbox, or
distributed file system).

The command-line tool is called jj for now because it's easy to type and easy
to replace (rare in English). The project is called "Jujutsu" because it
matches "jj".

Jujutsu is relatively young, with lots of work to still be done. If you have
any questions, or want to talk about future plans, please join us on Discord
Discord or start a GitHub Discussion; the developers monitor both channels.

Important
Jujutsu is an experimental version control system. While Git compatibility is
stable, and most developers use it daily for all their needs, there may still
be work-in-progress features, suboptimal UX, and workflow gaps that make it
unusable for your particular use.

%package -n %{name}-bash-completion
Summary:        Bash Completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash-completion)
BuildArch:      noarch

%description -n %{name}-bash-completion
Bash command line completion support for %{name}.

%package -n %{name}-fish-completion
Summary:        Fish Completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description -n %{name}-fish-completion
Fish command line completion support for %{name}.

%package -n %{name}-zsh-completion
Summary:        Zsh Completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description -n %{name}-zsh-completion
zsh command line completion support for %{name}.

%package -n %{name}-nushell-completion
Summary:        Nushell completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and nushell)
BuildArch:      noarch

%description -n %{name}-nushell-completion
nushell command line completion for %{name}

%prep
%autosetup -p 1 -a 1

%build
%{cargo_build}

%install
install -D -d -m 0755 %{buildroot}%{_bindir}
install -m 0755 %{_builddir}/%{name}-%{version}/target/release/%{binary_name} %{buildroot}%{_bindir}/%{binary_name}

# create the bash completion file
mkdir -p %{buildroot}%{_datarootdir}/bash-completion/completions/
%{buildroot}/%{_bindir}/%{binary_name} util completion bash > %{buildroot}%{_datarootdir}/bash-completion/completions/%{binary_name}

# create the fish completion file
mkdir -p %{buildroot}%{_datarootdir}/fish/vendor_completions.d/
%{buildroot}/%{_bindir}/%{binary_name} util completion fish > %{buildroot}%{_datarootdir}/fish/vendor_completions.d/%{binary_name}.fish

# create the zsh completion file
mkdir -p %{buildroot}%{_datarootdir}/zsh/site-functions/
%{buildroot}/%{_bindir}/%{binary_name} util completion zsh > %{buildroot}%{_datarootdir}/zsh/site-functions/_%{binary_name}

# create nushell completions
mkdir -p %{buildroot}%{_datarootdir}/nushell/vendor/autoload
%{buildroot}/%{_bindir}/%{binary_name} util completion nushell > %{buildroot}%{_datarootdir}/nushell/vendor/autoload/%{binary_name}.nu

%check
%{buildroot}/%{_bindir}/%{binary_name} --version | grep %{version}
rm -rf tests/contest/
%{cargo_test}

%files
%doc README.md
%license LICENSE
%{_bindir}/%{binary_name}

%files -n %{name}-bash-completion
%{_datarootdir}/bash-completion/completions/%{binary_name}

%files -n %{name}-fish-completion
%{_datarootdir}/fish/vendor_completions.d/%{binary_name}.fish

%files -n %{name}-zsh-completion
%{_datarootdir}/zsh/site-functions/_%{binary_name}

%files -n %{name}-nushell-completion
%dir %{_datarootdir}/nushell
%dir %{_datarootdir}/nushell/vendor
%dir %{_datarootdir}/nushell/vendor/autoload
%{_datarootdir}/nushell/vendor/autoload/%{binary_name}.nu

%changelog
