#
# spec file for package faugus-launcher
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

# This macro MUST be defined first in the spec file,
# as it is used by the python-rpm-macros package to determine the
# current runtime version used by the system, and inject the correct
# value into the {python_module} macro.
%{?single_pythons_311plus}

Name:           faugus-launcher
Version:        2.6.6
Release:        0
Summary:        A simple and lightweight app for running Windows games using UMU-Launcher
License:        MIT AND CC-BY-4.0 AND CC0-1.0
URL:            https://github.com/Faugus/faugus-launcher
# Get the source from tar_scm
Source0:        %{name}-%{version}.tar.xz
# Exclusions
Source1:        faugus-launcher.rpmlintrc
# License text for CC0-1.0 platform icons (Simple Icons)
Source2:        LICENSE.CC0-1.0
BuildRequires:  appstream-glib
BuildRequires:  desktop-file-utils
# To remove duplicated files
BuildRequires:  fdupes
BuildRequires:  gtk4-tools
# Faugus BuildDeps
BuildRequires:  meson
# Python version management
BuildRequires:  python-rpm-macros
Requires:       %{python_module Pillow}
# Runtime python module dependencies
Requires:       %{python_module base}
Requires:       %{python_module gobject}
Requires:       %{python_module icoextract}
Requires:       %{python_module pefile}
Requires:       %{python_module psutil}
Requires:       %{python_module requests}
Requires:       %{python_module vdf}
Requires:       typelib(Adw) = 1
# GObject Introspection typelibs for GTK4, libadwaita, libmanette and WebKitGTK
Requires:       typelib(Gtk) = 4.0
Requires:       typelib(Manette) = 0.2
Requires:       typelib(WebKit) = 6.0
Recommends:     ca-certificates-steamtricks
Recommends:     gamemode%{?_isa}
Recommends:     gamescope
Recommends:     libvkd3d-utils1%{?_isa}
Recommends:     libvkd3d1%{?_isa}
Recommends:     mangohud%{?_isa}
Recommends:     ntsync-autoload
Recommends:     ntsync-autoload-udev-rules
Obsoletes:      faugus-launcher < %{version}
BuildArch:      noarch

# Only install gaming selinux policy on SLE +16 / Leap +16 / Tumbleweed / Slowroll
%if 0%{?suse_version} >= 1600 || 0%{?is_opensuse}
Requires:       (selinux-policy-targeted-gaming if selinux-policy-targeted)
%endif

%description
A simple and lightweight app for running Windows games using UMU-Launcher/UMU-Proton.

# Lang subpackage
%lang_package

%prep
%autosetup -n %{name}-%{version}

# Fix for shebangs & executable bits on current versions
find faugus/ -type f -name '*.py' -exec sed -i '1{/^#!.*python/d}' {} +
find faugus/ -type f -name '*.py' -exec chmod 0644 {} +

%build
# Compile faugus-launcher
%meson
%meson_build

%install
# Install faugus-launcher
%meson_install

# Fix bytecode mtime for SLE 16 / Leap 16.x / Tumbleweed / Slowroll
find %{buildroot}%{python3_sitelib} -name "*.pyc" -delete
python3 -m compileall -d %{python3_sitelib} %{buildroot}%{python3_sitelib}/faugus/

# Faugus ships SVG files with the executable bit enabled, so we fix that here.
chmod 0644 %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/*.svg

# Handle license files
rm -rf %{buildroot}%{_defaultlicensedir}/%{name}/LICENSE
cp LICENSE %{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.code
cp assets/LICENSE %{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.assets
cp %{SOURCE2} %{buildroot}%{_defaultlicensedir}/%{name}/LICENSE.CC0-1.0

# Remove duplicated files
%fdupes %{buildroot}%{_datadir}

# Lang files
%find_lang faugus-launcher %{name}.lang

%check
# Checks for desktop files and appstream metadata
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop
appstream-util validate-relax --nonet %{buildroot}%{_datadir}/metainfo/*.xml

%files
%dir %{_defaultlicensedir}/%{name}
%license %{_defaultlicensedir}/%{name}/LICENSE.code
%license %{_defaultlicensedir}/%{name}/LICENSE.assets
%license %{_defaultlicensedir}/%{name}/LICENSE.CC0-1.0

# Application data
%dir %{_datadir}/faugus-launcher
%{_datadir}/faugus-launcher/*

# Binaries
%{_bindir}/faugus-launcher

# Icons
%{_datadir}/icons/hicolor/*

# .desktop files
%{_datadir}/applications/*.desktop

# Metainfo
%{_datadir}/metainfo/io.github.Faugus.faugus-launcher.metainfo.xml

# Python modules
%{python3_sitelib}/faugus/

# Language files for the subpackage
%files lang -f %{name}.lang

%changelog
