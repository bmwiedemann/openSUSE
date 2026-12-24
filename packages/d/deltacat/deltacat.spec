#
# spec file for package deltacat
#
# Copyright (c) 2026 SUSE LLC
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


%define pythons python3
Name:           deltacat
Version:        0.3.0
Release:        0
Summary:        Delta Chat client in the style of nheko
License:        GPL-3.0-or-later
URL:            https://github.com/aylen384/deltacat
Source0:        https://github.com/aylen384/deltacat/archive/refs/tags/%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  hicolor-icon-theme
BuildRequires:  python-rpm-macros
BuildRequires:  %{python_module base >= 3.10}
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module setuptools >= 77}
BuildRequires:  %{python_module wheel}
Requires:       python3-deltachat_rpc_client >= 2.0
Requires:       python3-numpy
Requires:       python3-pyside6 >= 6.8
Requires:       python3-zxing-cpp >= 2.2
Requires:       deltachat-rpc-server >= 2.0
BuildArch:      noarch

%description
A Delta Chat desktop client written in Python and Qt Quick (PySide6),
styled after the nheko Matrix client.

%prep
%autosetup -p1

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

%files
%doc README.md
%{_bindir}/deltacat
%{python_sitelib}/deltacat
%{python_sitelib}/deltacat-%{version}*-info
%{_datadir}/applications/deltacat.desktop
%{_datadir}/icons/hicolor/scalable/apps/deltacat.svg
%{_datadir}/metainfo/chat.deltacat.DeltaCat.metainfo.xml

%changelog
