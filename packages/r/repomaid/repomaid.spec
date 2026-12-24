#
# spec file for package repomaid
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


%{?sle15_python_module_pythons}%{!?sle15_python_module_pythons:%define pythons %{primary_python}}
Name:           repomaid
Version:        0.2.0
Release:        0
Summary:        Qt 6 desktop application that cleans stale local Git repositories
License:        GPL-3.0-or-later AND CC0-1.0
URL:            https://github.com/guoyunhe/repomaid
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  %{python_module base}
BuildRequires:  %{python_module hatchling >= 1.27}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module pyside6 >= 6.8}
BuildRequires:  %{python_module pytest}
BuildRequires:  %{python_module wheel}
BuildRequires:  appstream-glib
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gettext-tools
BuildRequires:  git
BuildRequires:  hicolor-icon-theme
BuildRequires:  make
BuildRequires:  python-rpm-macros
Requires:       python3-pyside6 >= 6.8
Requires:       git
BuildArch:      noarch

%description
Repo Maid is a Python 3 and Qt 6 desktop application for GNU/Linux that
keeps local Git repositories spotless by sweeping away stale projects.
It scans folders for repositories, shows repository size, dependency
size, last modified time, uncommitted changes, unpushed commits and main
programming language, and can automatically clean stale dependencies or
move stale repositories to the trash.

%prep
%autosetup

%build
%make_build mo
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%check
export QT_QPA_PLATFORM=offscreen
%pytest
desktop-file-validate %{buildroot}%{_datadir}/applications/me.guoyunhe.repomaid.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/me.guoyunhe.repomaid.metainfo.xml

%files
%license LICENSE
%doc README.md
%{_bindir}/repo-maid
%dir %{python_sitelib}/repomaid
%{python_sitelib}/repomaid/*.py
%{python_sitelib}/repomaid/__pycache__
%{python_sitelib}/repomaid/py.typed
%dir %{python_sitelib}/repomaid/locale
%dir %{python_sitelib}/repomaid/locale/zh_CN
%dir %{python_sitelib}/repomaid/locale/zh_CN/LC_MESSAGES
%lang(zh_CN) %{python_sitelib}/repomaid/locale/zh_CN/LC_MESSAGES/me.guoyunhe.repomaid.mo
%dir %{python_sitelib}/repomaid/locale/zh_TW
%dir %{python_sitelib}/repomaid/locale/zh_TW/LC_MESSAGES
%lang(zh_TW) %{python_sitelib}/repomaid/locale/zh_TW/LC_MESSAGES/me.guoyunhe.repomaid.mo
%{python_sitelib}/repo_maid-%{version}.dist-info
%{_datadir}/applications/me.guoyunhe.repomaid.desktop
%{_datadir}/icons/hicolor/scalable/apps/me.guoyunhe.repomaid.svg
%{_datadir}/metainfo/me.guoyunhe.repomaid.metainfo.xml

%changelog
