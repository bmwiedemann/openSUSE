#
# spec file for package zellij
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


%if "x%{?rust_tier1_arches}" == "x"
%global rust_tier1_arches x86_64
%endif

%bcond_with     test
Name:           zellij
Version:        0.46.1
Release:        0
Summary:        Terminal workspace with batteries included
License:        MIT
URL:            https://github.com/zellij-org/zellij
Source0:        %{name}-%{version}.tar.zst
Source1:        vendor.tar.zst
BuildRequires:  cargo
BuildRequires:  cargo-packaging
BuildRequires:  zstd
%if 0%{?suse_version} > 1500
BuildRequires:  mandown
%endif

ExclusiveArch:  %{rust_tier1_arches}
%if %{with test}
BuildRequires:  pkgconfig(openssl)
%endif

%description
Zellij is a workspace aimed at developers, ops-oriented people and anyone who loves the terminal.
At its core, it is a terminal multiplexer (similar to tmux and screen), but this is merely its
infrastructure layer.

Zellij includes a layout system, and a plugin system allowing one to create plugins in any
language that compiles to WebAssembly.

%package bash-completion
Summary:        Bash Completion for %{name}
Group:          System/Shells
Supplements:    (%{name} and bash-completion)
Requires:       bash-completion
BuildArch:      noarch

%description bash-completion
Bash command-line completion support for %{name}.

%package fish-completion
Summary:        Fish Completion for %{name}
Group:          System/Shells
Supplements:    (%{name} and fish)
Requires:       fish
BuildArch:      noarch

%description fish-completion
Fish command-line completion support for %{name}.

%package zsh-completion
Summary:        Zsh Completion for %{name}
Group:          System/Shells
Supplements:    (%{name} and zsh)
Requires:       zsh
BuildArch:      noarch

%description zsh-completion
Zsh command-line completion support for %{name}.

%prep
%autosetup -a1 -p1
# Remove prebuilt binaries
rm -v zellij-utils/assets/plugins/*

%build
# First rebuilt plugins we just deleted
# Note: RUSTFLAGS break linking with WASM-files, so we don't use the cargo_build-macro here
for plugin in default-plugins/*; do
  pushd "${plugin}"
  cargo --offline build --release --target=wasm32-wasip1
  popd
done

# Move the results to the place they are expected
mv -v target/wasm32-wasip1/release/*.wasm zellij-utils/assets/plugins/

# Build zellij proper
%{cargo_build} --features unstable

for shell in "zsh" "bash" "fish"
do
  ./target/release/%{name} setup --generate-completion "${shell}" > target/%{name}."$shell"
done

%install
install -Dm644 -T ./target/zellij.bash %{buildroot}%{_datadir}/bash-completion/completions/zellij
install -Dm644 -T ./target/zellij.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/zellij.fish
install -Dm644 -T ./target/zellij.zsh %{buildroot}%{_datadir}/zsh/site-functions/_zellij
install -Dm644 -T %{_builddir}/%{name}-%{version}/assets/logo.png %{buildroot}%{_datadir}/pixmaps/%{name}.png
install -Dm644 -T %{_builddir}/%{name}-%{version}/assets/dev.zellij.Zellij.desktop %{buildroot}%{_datadir}/applications/dev.zellij.Zellij.desktop
install -Dm644 -T %{_builddir}/%{name}-%{version}/assets/dev.zellij.Zellij.metainfo.xml %{buildroot}%{_datadir}/metainfo/dev.zellij.Zellij.metainfo.xml
install -Dm644 -T %{_builddir}/%{name}-%{version}/zellij-utils/assets/icons/logo128.png %{buildroot}%{_datadir}/icons/hicolor/128x128/apps/dev.zellij.Zellij.png
install -Dm644 -T %{_builddir}/%{name}-%{version}/zellij-utils/assets/icons/logo256.png %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/dev.zellij.Zellij.png
install -Dm644 -T %{_builddir}/%{name}-%{version}/zellij-utils/assets/icons/logo512.png %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/dev.zellij.Zellij.png

%{cargo_install} --features unstable

install -d -m 0755 %{buildroot}%{_datadir}/%{name}
cp -av example/themes %{buildroot}%{_datadir}/%{name}

%if %{with test}
%check
%{cargo_test}
%endif

%files
%{_bindir}/zellij
%{_bindir}/zellij-terminal
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/themes
%{_datadir}/pixmaps/*
%{_datadir}/applications/*
%{_datadir}/icons/*
%{_datadir}/metainfo/*

%license LICENSE.md
%doc README.md docs/ARCHITECTURE.md docs/TERMINOLOGY.md docs/THIRD_PARTY_INSTALL.md

%files bash-completion
%{_datadir}/bash-completion/*

%files fish-completion
%dir %{_datadir}/fish
%{_datadir}/fish/*

%files zsh-completion
%dir %{_datadir}/zsh
%{_datadir}/zsh/*

%changelog
