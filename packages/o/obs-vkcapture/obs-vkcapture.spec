#
# spec file for package obs-vkcapture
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

Name:           obs-vkcapture
Version:        1.5.6
Release:        0
ExclusiveArch:  x86_64 aarch64
Summary:        OBS plugin for Vulkan/OpenGL game capture on Linux
License:        GPL-2.0-or-later
URL:            https://github.com/nowrep/obs-vkcapture
Source0:        https://github.com/nowrep/obs-vkcapture/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        %{name}-rpmlintrc
BuildRequires:  Mesa-libEGL-devel
BuildRequires:  Mesa-libGL-devel
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  glslang-devel
BuildRequires:  obs-studio-devel
BuildRequires:  simde-devel
BuildRequires:  vulkan-devel
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(x11)
Recommends:     obs-studio
%ifarch x86_64
Recommends:     obs-vkcapture-32bit
%endif
Provides:       libobs_glcapture = %{version}
Obsoletes:      libobs_glcapture < %{version}
Provides:       libobs_vkcapture = %{version}
Obsoletes:      libobs_vkcapture < %{version}

%description
OBS plugin and host-side Vulkan/OpenGL capture layer.
Can be used with system OBS Studio, or with Flatpak OBS Studio (requires host vkcapture).

%prep
%autosetup

%build
%cmake
%cmake_build

%install
%cmake_install
%fdupes %{buildroot}%{_prefix}

%files
%license LICENSE
%doc README.md
%{_bindir}/obs-gamecapture
%{_bindir}/obs-glcapture
%{_bindir}/obs-vkcapture
%{_libdir}/libVkLayer_obs_vkcapture.so
%dir %{_libdir}/obs_glcapture
%{_libdir}/obs_glcapture/libobs_glcapture.so
%dir %{_libdir}/obs-plugins
%{_libdir}/obs-plugins/linux-vkcapture.so
%dir %{_datadir}/obs
%dir %{_datadir}/obs/obs-plugins
%{_datadir}/obs/obs-plugins/linux-vkcapture/
%dir %{_datadir}/vulkan
%dir %{_datadir}/vulkan/implicit_layer.d
%{_datadir}/vulkan/implicit_layer.d/obs_vkcapture_%{__isa_bits}.json

%changelog
