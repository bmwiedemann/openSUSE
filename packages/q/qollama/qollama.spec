#
# spec file for package qollama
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

Name:           qollama
Version:        1.1+git20250314.219902db
Release:        0
Summary:        Cross-platform Qt client for Ollama
# QOllama is MIT. QtWaitingSpinner is MIT, QGalleryWidget is Apache-2.0;
# both are statically compiled into the binary.
License:        Apache-2.0 AND MIT
URL:            https://github.com/farleyrunkel/qollama
Source0:        %{name}-%{version}.tar.gz
Source1:        QtWaitingSpinner-a1325a2ef1bac0ce37e9fe05d7be26554e33bba5.tar.gz
Source2:        QGalleryWidget-88f27ccbd7cd5555ff885bffcf3f7e2b77498b25.tar.gz
Source3:        qollama.desktop
Patch0:         qollama-linux-paths.patch
Patch1:         qollama-qgallerywidget-return.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  cmake(Qt6Network)
BuildRequires:  cmake(Qt6Test)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  pkgconfig(python3)
BuildRequires:  pkgconfig(python3-embed)
Recommends:     ollama

%description
QOllama is a cross-platform graphical client for Ollama built with Qt 6.
It provides a chat interface, model management, and prompt templates.

%prep
%autosetup -N
mkdir -p src/3rdParty/spinner src/3rdParty/qgallerywidget
tar -xzf %{SOURCE1} -C src/3rdParty/spinner --strip-components=1
tar -xzf %{SOURCE2} -C src/3rdParty/qgallerywidget --strip-components=1
%autopatch -p1
cp src/3rdParty/spinner/LICENSE LICENSE.QtWaitingSpinner
cp src/3rdParty/qgallerywidget/LICENSE LICENSE.QGalleryWidget

%build
%cmake
%cmake_build

%install
%cmake_install
install -Dm0644 %{SOURCE3} %{buildroot}%{_datadir}/applications/qollama.desktop
install -Dm0644 resources/images/icon.png %{buildroot}%{_datadir}/pixmaps/qollama.png
install -d %{buildroot}%{_datadir}/qollama/gpts/prompts

%check
export QT_QPA_PLATFORM=offscreen
%ctest

%files
%license LICENSE.txt LICENSE.QtWaitingSpinner LICENSE.QGalleryWidget
%doc README.md
%dir %{_datadir}/qollama
%{_datadir}/qollama/config.json
%{_datadir}/qollama/models/
%dir %{_datadir}/qollama/gpts
%dir %{_datadir}/qollama/gpts/prompts
%{_datadir}/applications/qollama.desktop
%{_datadir}/pixmaps/qollama.png
%{_bindir}/qollama

%changelog
