#
# spec file for package streamdeck-linux-gui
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


# Build the application against the distribution's primary python flavor
# only (this is an application, not a multi-flavour python library); follow
# %%{primary_python} so it stays correct as the primary interpreter moves.
%define pythons %{primary_python}
Name:           streamdeck-linux-gui
Version:        4.1.5
Release:        0
Summary:        Stream Deck tools (service, Web Interface, and UI)
License:        MIT
URL:            https://streamdeck-linux-gui.github.io/streamdeck-linux-gui/
Source:         https://files.pythonhosted.org/packages/source/s/streamdeck_linux_gui/streamdeck_linux_gui-%{version}.tar.gz
Source1:        70-streamdeck.rules
BuildRequires:  %{python_module pip}
BuildRequires:  %{python_module poetry-core}
BuildRequires:  fdupes
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  pkgconfig(udev)
Requires:       %{primary_python}-CairoSVG >= 2.9.0
Requires:       %{primary_python}-Pillow >= 12.3.0
Requires:       %{primary_python}-evdev >= 1.6.1
Requires:       %{primary_python}-filetype >= 1.0.10
Requires:       %{primary_python}-importlib-metadata >= 6.8.0
Requires:       %{primary_python}-pyside6 >= 6.10.1
Requires:       %{primary_python}-streamdeck >= 0.9.5
Conflicts:      streamdeck-ui
Provides:       streamdeck-ui = %{version}
Obsoletes:      streamdeck-ui < %{version}
BuildArch:      noarch

%description
A service, Web Interface, and UI for interacting with your computer using a Stream Deck

%prep
%autosetup -p1 -n streamdeck_linux_gui-%{version}

%build
%pyproject_wheel

%install
%pyproject_install
%python_expand %fdupes %{buildroot}%{$python_sitelib}

install -D -m0644 %{SOURCE1} %{buildroot}%{_udevrulesdir}/70-streamdeck.rules

%check
%python_expand PYTHONPATH=%{buildroot}%{$python_sitelib} $python -B -c "import streamdeck_ui"

%files
%license LICENSE
%doc README.md
%{_bindir}/streamdeck
%{_bindir}/streamdeckc
%{python_sitelib}/streamdeck_ui
%{python_sitelib}/streamdeck_linux_gui-*.dist-info
%{_udevrulesdir}/70-streamdeck.rules

%changelog
