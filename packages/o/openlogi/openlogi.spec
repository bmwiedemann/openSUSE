#
# spec file for package openlogi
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


%global gpui_kit_rev 1ac69bd51f744f3664361d9abd609bfc16de489f
Name:           openlogi
Version:        0.9.0
Release:        0
Summary:        Open-source Logitech HID++ device manager
License:        MIT OR Apache-2.0
URL:            https://github.com/AprilNEA/OpenLogi
Source0:        https://github.com/AprilNEA/OpenLogi/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
Source2:        https://github.com/AprilNEA/gpui-kit/archive/%{gpui_kit_rev}.tar.gz#/gpui-kit-%{gpui_kit_rev}.tar.gz
BuildRequires:  cargo
BuildRequires:  clang
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.99
BuildRequires:  systemd-rpm-macros
BuildRequires:  zstd
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(vulkan)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(x11-xcb)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(xkbcommon-x11)

%description
OpenLogi is a native, local-first alternative to Logitech Options+.

It supports Logitech HID++ devices and provides button remapping,
DPI adjustment, scrolling controls, SmartShift, and device profiles.

%prep
%autosetup -n OpenLogi-%{version} -a 1
%setup -q -D -T -n OpenLogi-%{version} -a 2

test -f gpui-kit-%{gpui_kit_rev}/themes/catppuccin.json

%build
export CARGO_NET_OFFLINE=true
export OPENLOGI_THEMES_DIR="$PWD/gpui-kit-%{gpui_kit_rev}/themes"

test -f "$OPENLOGI_THEMES_DIR/catppuccin.json"

cargo build --release --locked --offline \
    -p openlogi \
    -p openlogi-desktop \
    -p openlogi-overlay \
    -p openlogi-agent

%install
for binary in openlogi openlogi-desktop openlogi-overlay openlogi-agent; do
    install -Dm0755 target/release/$binary \
        %{buildroot}%{_bindir}/$binary
done

install -Dm0644 packaging/linux/udev/70-openlogi.rules \
    %{buildroot}%{_udevrulesdir}/70-openlogi.rules

install -Dm0644 packaging/linux/systemd/openlogi-agent.service \
    %{buildroot}%{_userunitdir}/openlogi-agent.service

install -Dm0644 packaging/linux/desktop/openlogi.desktop \
    %{buildroot}%{_datadir}/applications/openlogi.desktop

for size in 16 32 48 64 128 256 512; do
    install -Dm0644 design/icon/openlogi-${size}.png \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/openlogi.png
done

install -Dm0644 design/icon/openlogi.png \
    %{buildroot}%{_datadir}/icons/hicolor/1024x1024/apps/openlogi.png

%files
%license LICENSE-APACHE LICENSE-MIT
%doc README.md
%{_bindir}/openlogi
%{_bindir}/openlogi-desktop
%{_bindir}/openlogi-overlay
%{_bindir}/openlogi-agent
%{_udevrulesdir}/70-openlogi.rules
%{_userunitdir}/openlogi-agent.service
%{_datadir}/applications/openlogi.desktop
%{_datadir}/icons/hicolor/*/apps/openlogi.png

%changelog
