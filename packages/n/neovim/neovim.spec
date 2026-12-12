#
# spec file for package neovim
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


%if 0%{?suse_version} <= 1650
%bcond_with    luajit
%else
%bcond_without luajit
%endif
%define         _name nvim
%define         appid org.neovim.nvim
Name:           neovim
Version:        0.13.0
Release:        0
Summary:        Vim-fork focused on extensibility and agility
License:        Apache-2.0 AND Vim AND GPL-3.0-or-later AND CC-BY-3.0
URL:            https://neovim.io/
Source0:        https://github.com/neovim/neovim/archive/v%{version}/%{name}-%{version}.tar.gz
Source1:        sysinit.vim
Source3:        suse-spec-template
Source4:        spec.vim
Source5:        tree-sitter-system.lua
Source10:       https://github.com/neovim/deps/raw/06ef2b58b0876f8de1a3f5a710473dcd7afff251/opt/lua-dev-deps.tar.gz
# PATCH-FEATURE-OPENSUSE disable-version-check.patch mcepl@suse.com
# Disable availability of updates from upstream
Patch0:         disable-version-check.patch
BuildRequires:  cmake >= 3.16
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  filesystem
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  gperf
BuildRequires:  hicolor-icon-theme
BuildRequires:  hostname
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  unzip
BuildRequires:  pkgconfig(libluv)
BuildRequires:  pkgconfig(libutf8proc) >= 2.10.0
BuildRequires:  pkgconfig(libuv) >= 1.50.0
BuildRequires:  pkgconfig(tree-sitter) >= 0.26.1
BuildRequires:  pkgconfig(unibilium) >= 2.1.2
BuildRequires:  pkgconfig(vterm) >= 0.3.3
BuildRequires:  treesitter_grammar(tree-sitter-vimdoc)
Requires:       gperf
Requires:       libvterm0 >= 0.3
Requires:       tree-sitter >= 0.25.0
Requires:       tree-sitter-c >= 0.23.4
Requires:       tree-sitter-lua >= 0.3.0
Requires:       tree-sitter-markdown >= 0.4.1
Requires:       tree-sitter-python
Requires:       tree-sitter-query >= 0.5.1
Requires:       tree-sitter-vim >= 0.5.0
Requires:       tree-sitter-vimdoc >= 3.0.1
Requires:       xdg-utils
Recommends:     inotify-tools
Recommends:     wl-clipboard
Recommends:     xsel
Suggests:       python3-neovim
Suggests:       ripgrep
%if %{with luajit}
BuildRequires:  luajit-bit32
BuildRequires:  luajit-compat-5.3
BuildRequires:  luajit-devel
BuildRequires:  luajit-lpeg
BuildRequires:  luajit-luarocks
BuildRequires:  luajit-luv
Requires:       luajit-bit32
Requires:       luajit-compat-5.3
Requires:       luajit-lpeg
Requires:       luajit-luarocks
Requires:       luajit-luv
%else
BuildRequires:  lua51-bit32
BuildRequires:  lua51-compat-5.3
BuildRequires:  lua51-devel
BuildRequires:  lua51-lpeg
BuildRequires:  lua51-luarocks
BuildRequires:  lua51-luv
BuildRequires:  pkgconfig(lua5.1)
Requires:       lua51-bit32
Requires:       lua51-compat-5.3
Requires:       lua51-lpeg
Requires:       lua51-luarocks
Requires:       lua51-luv
%endif

%lang_package

%description
Neovim is a refactor - and sometimes redactor - in the tradition of
Vim, which itself derives from Stevie. It is not a rewrite, but a
continuation and extension of Vim. Many rewrites, clones, emulators
and imitators exist; some are very clever, but none are Vim. Neovim
strives to be a superset of Vim, notwithstanding some intentionally
removed misfeatures; excepting those few and carefully-considered
excisions, Neovim is Vim. It is built for users who want the good
parts of Vim, without compromise, and more.

%prep
%autosetup -p1

# Remove __DATE__ and __TIME__.
BUILD_TIME=$(LC_ALL=C date -ur %{_sourcedir}/%{name}.changes +'%{H}:%{M}')
BUILD_DATE=$(LC_ALL=C date -ur %{_sourcedir}/%{name}.changes +'%{b} %{d} %{Y}')
sed -i "s/__TIME__/\"$BUILD_TIME\"/" $(grep -rl '__TIME__')
sed -i "s/__DATE__/\"$BUILD_DATE\"/" $(grep -rl '__DATE__')

# setup unit test dependency
rm -rf build
mkdir -p build/build/downloads/lua_dev_deps/
cp %{SOURCE10} build/build/downloads/lua_dev_deps/

%build
%cmake -DCMAKE_BUILD_TYPE=RelWithDebInfo \
       -DPREFER_LUA=%{?with_luajit:OFF}%{!?with_luajit:ON} \
       -DLUA_PRG=%{_bindir}/%{?with_luajit:luajit}%{!?with_luajit:lua} \
%if %{with luajit}
       -DLUAJIT_INCLUDE_DIR:PATH=%(pkg-config --cflags-only-I luajit|cut -c 3-) \
%endif
       -DUSE_BUNDLED=OFF -DLUAJIT_USE_BUNDLED=OFF  \
       -DCMAKE_SKIP_RPATH=ON -DCMAKE_VERBOSE_MAKEFILE=ON \
       -DCMAKE_COLOR_MAKEFILE=OFF -DLTO_ENABLE=ON \
       -DCMAKE_C_FLAGS_RELWITHDEBINFO="$opts" \
       -DCMAKE_INSTALL_PREFIX:PATH=%{_prefix} \
       -DENABLE_TRANSLATIONS=ON \
       -DLIBLUV_INCLUDE_DIR:PATH=%{lua_incdir}
%cmake_build

%install
%cmake_install

# system-wide configuration file
install -D -m 644 -p %{SOURCE1} %{buildroot}%{_sysconfdir}/%{_name}/sysinit.vim
ln -sf  %{_sysconfdir}/nvim/sysinit.vim %{buildroot}%{_datadir}/%{_name}/sysinit.vim

# install SUSE specific spec template
install -p -m 644 %{SOURCE3} %{buildroot}%{_datadir}/%{_name}/template.spec
install -p -m 644 %{SOURCE4} %{buildroot}%{_datadir}/%{_name}/runtime/plugin/spec.vim

desktop-file-install --dir=%{buildroot}%{_datadir}/applications \
    runtime/%{appid}.desktop
install -Dm0644 runtime/%{_name}.png %{buildroot}%{_datadir}/pixmaps/%{_name}.png
install -Dm0644 runtime/%{appid}.appdata.xml %{buildroot}%{_datadir}/metainfo/%{appid}.appdata.xml

# vim/site directories for plugins shared with vim
mkdir -p %{buildroot}%{_datadir}/vim/site/{after,after/syntax,autoload,colors,doc,ftdetect,plugin,syntax}

# universal loader for the system-wide tree-sitter parsers
install -Dm0644 %{SOURCE5} %{buildroot}%{_datadir}/%{_name}/runtime/plugin/tree-sitter-system.lua

%fdupes %{buildroot}
%find_lang %{_name}

%check
mkdir -p runtime/parser
%if 0%{?suse_version} <= 1650
ln -sf %{_libdir}/tree_sitter/vimdoc.so runtime/parser
%else
ln -sf %{_libdir}/tree-sitter/libtree-sitter-vimdoc.so runtime/parser/vimdoc.so
%endif
%if 0%{?suse_version} > 1650
%ifnarch %{power64} s390x
# old tests
%make_build USE_BUNDLED=OFF oldtest
%endif
# functional tests
%ifarch %{arm64} %{x86_64}
%make_build USE_BUNDLED=OFF unittest
%endif
%endif

%files
%license LICENSE.txt
%doc CONTRIBUTING.md README.md
%config(noreplace) %{_sysconfdir}/nvim/sysinit.vim
%dir %{_datadir}/vim
%dir %{_datadir}/vim/site
%dir %{_datadir}/vim/site/after
%dir %{_datadir}/vim/site/after/*
%dir %{_datadir}/vim/site/autoload
%dir %{_datadir}/vim/site/colors
%dir %{_datadir}/vim/site/doc
%dir %{_datadir}/vim/site/ftdetect
%dir %{_datadir}/vim/site/plugin
%dir %{_datadir}/vim/site/syntax
%dir %{_sysconfdir}/%{_name}
%{_bindir}/%{_name}
%{_datadir}/%{_name}
%{_datadir}/applications/%{appid}.desktop
%{_datadir}/icons/hicolor/128x128/apps/%{_name}.png
%{_datadir}/metainfo/%{appid}.appdata.xml
%{_datadir}/pixmaps/%{_name}.png
%{_mandir}/man?/%{_name}.?%{?ext_man}

%files lang -f %{_name}.lang

%changelog
