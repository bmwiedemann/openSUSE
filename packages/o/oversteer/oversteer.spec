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

Name:           oversteer
Version:        0.8.3
Release:        0
Summary:        Steering wheel manager
License:        GPL-3.0-or-later
Group:          Hardware/Joystick
URL:            https://github.com/berarma/oversteer
Source:         https://github.com/berarma/oversteer/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildRequires:  desktop-file-utils
BuildRequires:  fdupes
BuildRequires:  gettext
BuildRequires:  hicolor-icon-theme
BuildRequires:  meson
BuildRequires:  python-rpm-generators
BuildRequires:  python3-devel
BuildRequires:  python3-evdev
BuildRequires:  python3-gobject-devel
BuildRequires:  python3-matplotlib
BuildRequires:  python3-pyudev
BuildRequires:  python3-pyxdg
BuildRequires:  python3-scipy
BuildRequires:  udev
Requires:       python3-evdev
Requires:       python3-matplotlib-gtk3
Requires:       python3-pycairo
Requires:       python3-pyudev
Requires:       python3-pyxdg
Requires:       python3-scipy
BuildArch:      noarch
%{?python_enable_dependency_generator}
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
