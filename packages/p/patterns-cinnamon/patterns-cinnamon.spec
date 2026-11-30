#
# spec file for package patterns-cinnamon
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


Name:           patterns-cinnamon
Version:        20261120
Release:        0
Summary:        Patterns for Installation (Cinnamon)
License:        GPL-2.0-or-later AND LGPL-2.1-only
URL:            https://github.com/openSUSE/patterns
Source0:        %{name}-rpmlintrc
BuildRequires:  patterns-rpm-macros

%description
This is an internal package that is used to create the patterns as part
of the installation source setup.  Installation of this package does
not make sense.

This particular package contains the Cinnamon patterns.

################################################################################

%package cinnamon
Summary:        Cinnamon Desktop Environment
Provides:       pattern() = cinnamon
Provides:       pattern-icon() = pattern-cinnamon
Provides:       pattern-order() = 1350
Provides:       pattern-visible()
Requires:       pattern() = cinnamon_basis
Requires:       pattern() = x11
Recommends:     pattern() = office
# blueberry is not shipped in Factory; use blueman instead (blueberry is a Mint fork of blueman)
Recommends:     blueman
Recommends:     drawing
%pattern_graphicalenvironments
%{obsolete_legacy_pattern cinnamon}
# SECTION Doc viewer, image viewer, video and music players
Recommends:     celluloid
Recommends:     pix
Recommends:     rhythmbox
Recommends:     xviewer
# /SECTION
# SECTION Other utilities
Recommends:     baobab
Recommends:     colord
Recommends:     gnome-calculator
Recommends:     gnome-calendar
Recommends:     gnome-disk-utility
Recommends:     gnome-font-viewer
Recommends:     gnome-screenshot
Recommends:     gnote
Recommends:     gucharmap
Recommends:     seahorse
Recommends:     simple-scan
# /SECTION

%description cinnamon
Cinnamon is a modern Linux desktop which provides advanced innovative
features and a traditional user experience. It's easy to use,
powerful and flexible.

%files cinnamon
%dir %{_defaultdocdir}/patterns
%{_defaultdocdir}/patterns/cinnamon.txt

################################################################################

%package cinnamon_basis
Summary:        Cinnamon Base System
Provides:       pattern() = cinnamon_basis
Provides:       pattern-extends() = cinnamon
Provides:       pattern-icon() = pattern-cinnamon
Provides:       pattern-order() = 1345
Requires:       pattern() = basesystem
Requires:       pattern() = x11
%pattern_graphicalenvironments
%{obsolete_legacy_pattern cinnamon_basis}
# SECTION Core functionality packages
Requires:       cinnamon
Requires:       cinnamon-control-center
Requires:       cinnamon-screensaver
Requires:       cinnamon-session
Requires:       cinnamon-settings-daemon
Requires:       cjs
# /SECTION
# SECTION Display manager with cinnamon customization
Recommends:     lightdm
Recommends:     lightdm-slick-greeter
# /SECTION
# SECTION Themes
Recommends:     mint-x-icon-theme
Recommends:     mint-y-icon-theme
# /SECTION
# SECTION Bare minimum cinnamon applications: terminal, text editor, file manager, doc reader
Recommends:     MozillaFirefox
Recommends:     file-roller
Recommends:     gnome-system-monitor
Recommends:     gnome-terminal
Recommends:     nemo
Recommends:     xed
Recommends:     xreader
# /SECTION
# SECTION Default Nemo extensions on Linux Mint
Recommends:     nemo-fileroller
Recommends:     nemo-preview
# /SECTION
# SECTION Low level functionality
Recommends:     avahi
Recommends:     desktop-data-openSUSE
Recommends:     gnome-keyring
Recommends:     gnome-keyring-pam
Recommends:     gnome-online-accounts
Recommends:     polkit-default-privs
Recommends:     shared-mime-info
Recommends:     xdg-user-dirs-gtk
Recommends:     yelp
# /SECTION
# SECTION Cinnamon has special support for Qt applications
Recommends:     qt5ct
# /SECTION
# SECTION Brandings: desktop-branding will Suggest cinnamon-branding-openSUSE
Suggests:       desktop-branding
Suggests:       gio-branding-openSUSE
Suggests:       lightdm-slick-greeter-branding-openSUSE
Suggests:       wallpaper-branding-openSUSE
# /SECTION

%description cinnamon_basis
Base packages for the cinnamon Desktop Environment

%files cinnamon_basis
%dir %{_defaultdocdir}/patterns
%{_defaultdocdir}/patterns/cinnamon_basis.txt

################################################################################

%prep

%build

%install
mkdir -p %{buildroot}/%{_defaultdocdir}/patterns/

for i in cinnamon cinnamon_basis; do
	echo "This file marks the pattern $i to be installed." \
		>"%{buildroot}/%{_defaultdocdir}/patterns/$i.txt"
done

%changelog
