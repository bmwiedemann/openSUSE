#
# spec file for package mitos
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


Name:           mitos
Version:        0.4.0
Release:        0
Summary:        A fast and minimal modal text editor
License:        MPL-2.0
URL:            https://github.com/%{name}-editor/%{name}
Source0:        https://github.com/%{name}-editor/%{name}/releases/download/v%{version}/%{name}-v%{version}-source.tar.xz#/%{name}-%{version}.tar.xz
Source1:        vendor.tar.zst
BuildRequires:  bash-completion
BuildRequires:  c++_compiler
BuildRequires:  c_compiler
BuildRequires:  cargo >= 1.97.1
BuildRequires:  cargo-packaging
BuildRequires:  fdupes
BuildRequires:  fish
BuildRequires:  hicolor-icon-theme
BuildRequires:  zsh
ExclusiveArch:  %{rust_tier1_arches}
Requires:       %{name}-runtime = %{version}-%{release}

%global mitos_runtime %{_libdir}/mitos/runtime

%description
Mitos is a modern, batteries-included, modal text editor written in Rust.
It is a fork of Helix and continues its selection-first editing model with
multi-select, built-in language server support, and tree-sitter-powered
syntax awareness.

%package runtime
Summary:        Runtime files for %{name}

%description runtime
Runtime files for Mitos, including compiled tree-sitter grammars, queries,
themes, dictionaries, and the tutor.

%prep
# The release source archive contains the pinned tree-sitter grammar sources.
%autosetup -a1 -c

%build
export MITOS_DEFAULT_RUNTIME=%{mitos_runtime}
%{cargo_build}
%{__cargo} run %{__cargo_common_opts} --offline --release \
    --package grammar-build --bin grammar-build

%check
./target/release/ms --version | grep -q "^mitos %{version}"

%install
# /usr/bin/ms conflicts with python*-modelscope-hub, so ship the command as mitos.
install -Dpm0755 target/release/ms %{buildroot}%{_bindir}/mitos
rm -rf runtime/grammars/sources
install -d %{buildroot}%{_libdir}/mitos
cp -a runtime %{buildroot}%{_libdir}/mitos/
install -Dpm0644 contrib/Mitos.desktop %{buildroot}%{_datadir}/applications/Mitos.desktop
sed -i -e 's/^TryExec=ms$/TryExec=mitos/' -e 's/^Exec=ms/Exec=mitos/' \
    %{buildroot}%{_datadir}/applications/Mitos.desktop
install -Dpm0644 contrib/Mitos.appdata.xml %{buildroot}%{_datadir}/metainfo/com.github.matoous.Mitos.metainfo.xml
install -Dpm0644 book/theme/favicon.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/Mitos.svg
install -d %{buildroot}%{_datadir}/bash-completion/completions
sed -e 's/_ms/_mitos/g' -e 's/\bms\b/mitos/g' contrib/completion/ms.bash \
    > %{buildroot}%{_datadir}/bash-completion/completions/mitos
install -d %{buildroot}%{_datadir}/fish/vendor_completions.d
sed -e 's/__ms/__mitos/g' -e 's/\bms\b/mitos/g' contrib/completion/ms.fish \
    > %{buildroot}%{_datadir}/fish/vendor_completions.d/mitos.fish
install -d %{buildroot}%{_datadir}/zsh/site-functions
sed -e 's/_ms/_mitos/g' -e 's/\bms\b/mitos/g' contrib/completion/ms.zsh \
    > %{buildroot}%{_datadir}/zsh/site-functions/_mitos
%fdupes %{buildroot}

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/mitos
%{_datadir}/applications/Mitos.desktop
%{_datadir}/metainfo/com.github.matoous.Mitos.metainfo.xml
%{_datadir}/icons/hicolor/scalable/apps/Mitos.svg
%{_datadir}/bash-completion/completions/mitos
%{_datadir}/fish/vendor_completions.d/mitos.fish
%{_datadir}/zsh/site-functions/_mitos

%files runtime
%license LICENSE
%dir %{_libdir}/mitos
%{mitos_runtime}

%changelog
