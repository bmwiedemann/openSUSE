#
# spec file for package geectl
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


Name:           geectl
Version:        0.5.11
Release:        0
Summary:        CLI for openSUSE packaging workflows
License:        Apache-2.0
URL:            https://github.com/geckonia/geectl
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
BuildRequires:  cargo-packaging
BuildRequires:  rust >= 1.100.1

%description
Geeko Controller (geectl) is a machine-first CLI for openSUSE packaging
workflows: one uniform command surface over OBS and Git - submit
requests, working copies, local podman
builds, changelog handling and more.

%package bash-completion
Summary:        Bash Completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash)
BuildArch:      noarch

%description bash-completion
The bash completion script for %{name}.

%package zsh-completion
Summary:        ZSH Completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
The zsh completion script for %{name}.

%package fish-completion
Summary:        Fish Completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
The fish completion script for %{name}.

%package osc-compat
Summary:        Osc compatibility symlink for %{name}
Requires:       %{name} = %{version}-%{release}
Conflicts:      osc
BuildArch:      noarch

%description osc-compat
The %{_bindir}/osc compatibility symlink that makes %{name} answer
the daily-driver osc commands (co, up, st, diff, log, add, ci, sr,
lbl, rbl, mbranch, maintained, mr). Installing this package removes osc.

%package -n opensuse-source-check
Summary:        Standalone openSUSE source validator CLI

%description -n opensuse-source-check
opensuse-source-check runs the openSUSE source validators over a
package checkout and reports findings, without OBS.

%package source_validator
Summary:        Binding replacing OBS service source_validator
Conflicts:      obs-service-source_validator

%description source_validator
Alternative provider of source_validator functionality in order to
allow user to use the opensuse-source-validator implementation
rather than to stick to perl based source_validator.

%prep
%autosetup -p1 -a1

%build
%{cargo_build} --all

%install
install -D -m 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}
install -D -m 0644 man/%{name}.1 %{buildroot}%{_mandir}/man1/%{name}.1
for m in man/%{name}-*.1; do
  install -D -m 0644 "$m" %{buildroot}%{_mandir}/man1/
done
install -D -m 0644 completions/%{name}.bash %{buildroot}%{_datadir}/bash-completion/completions/%{name}
install -D -m 0644 completions/%{name}.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/%{name}.fish
install -D -m 0644 completions/%{name}.zsh %{buildroot}%{_datadir}/zsh/site-functions/_%{name}
# Drop-in symlink for osc compatibility (activates the osc shim: the
# binary translates osc verbs when argv[0] names osc)
ln -sf %{_bindir}/%{name} %{buildroot}%{_bindir}/osc
install -D -m 0755 target/release/opensuse-source-check %{buildroot}%{_bindir}/opensuse-source-check
install -D -m 0644 crates/opensuse-source-validator/man/opensuse-source-check.1 %{buildroot}%{_mandir}/man1/opensuse-source-check.1
install -D -m 0755 target/release/source_validator %{buildroot}%{_prefix}/lib/obs/service/source_validator
install -D -m 0644 crates/opensuse-source-validator/obs/source_validator.service %{buildroot}%{_prefix}/lib/obs/service/source_validator.service
install -D -m 0644 crates/opensuse-source-validator/man/source_validator.1 %{buildroot}%{_mandir}/man1/source_validator.1

%files
%license LICENSE
%doc README.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}*.1%{?ext_man}

%files bash-completion
%license LICENSE
%{_datadir}/bash-completion

%files fish-completion
%license LICENSE
%{_datadir}/fish

%files zsh-completion
%license LICENSE
%{_datadir}/zsh

%files osc-compat
%license LICENSE
%{_bindir}/osc

%files -n opensuse-source-check
%license LICENSE
%{_bindir}/opensuse-source-check
%{_mandir}/man1/opensuse-source-check.1%{?ext_man}

%files source_validator
%license LICENSE
%dir %{_prefix}/lib/obs/
%dir %{_prefix}/lib/obs/service/
%{_prefix}/lib/obs/service/source_validator
%{_prefix}/lib/obs/service/source_validator.service
%{_mandir}/man1/source_validator.1%{?ext_man}

%changelog
