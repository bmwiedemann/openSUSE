#
# spec file for package oversteer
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

%define         pythons %{primary_python}

Name:           oversteer
Version:        0.8.3
Release:        0
Summary:        Steering wheel manager
License:        GPL-3.0-or-later
Group:          Hardware/Joystick
URL:            https://github.com/berarma/oversteer
Source:         https://github.com/berarma/oversteer/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  desktop-file-utils
BuildRequires:  gettext
BuildRequires:  %{python_module devel}
BuildRequires:  %{python_module pyudev}
BuildRequires:  %{python_module gobject-devel}
BuildRequires:  %{python_module pyxdg}
BuildRequires:  %{python_module evdev}
BuildRequires:  %{python_module matplotlib}
BuildRequires:  %{python_module scipy}
BuildRequires:  hicolor-icon-theme
BuildRequires:  udev
BuildRequires:  meson
BuildRequires:  python-rpm-generators
BuildRequires:  fdupes
Requires:       %{python_module pycairo}
Requires:       %{python_module evdev}
Requires:       %{python_module pyudev}
Requires:       %{python_module pyxdg}
Requires:       %{python_module scipy}
Requires:       %{python_module matplotlib-gtk3}
%{?python_enable_dependency_generator}
BuildArch:      noarch
%lang_package

%description
Oversteer is a desktop application to configure Logitech Wheels.

%check

%prep
%autosetup
# remove leftover editor garbage that gets %%installed otherwise
find . -iname ".*.swp" -type f -print -delete

%build
%meson
%meson_build

%install
%meson_install
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop
%find_lang %{name}

%files
%license LICENSE
%doc README.md
%{_bindir}/oversteer
%{python3_sitelib}/%{name}
%{_datadir}/metainfo/io.github.berarma.Oversteer.appdata.xml
%{_datadir}/applications/io.github.berarma.Oversteer.desktop
%{_datadir}/icons/hicolor/scalable/apps/io.github.berarma.Oversteer.svg
%{_udevrulesdir}/99-thrustmaster-wheel-perms.rules
%{_udevrulesdir}/99-logitech-wheel-perms.rules
%{_udevrulesdir}/99-fanatec-wheel-perms.rules

%files lang -f %{name}.lang

%changelog
