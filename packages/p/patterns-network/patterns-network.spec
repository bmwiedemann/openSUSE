#
# spec file for package patterns-network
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


%bcond_with betatest
Name:           patterns-network
Version:        20261120
Release:        0
Summary:        Patterns for Installation (Network)
License:        MIT
URL:            https://github.com/openSUSE/patterns
Source0:        %{name}-rpmlintrc
BuildRequires:  patterns-rpm-macros

%description
This is an internal package that is used to create the patterns as part
of the installation source setup.  Installation of this package does
not make sense.

This particular package contains the Network patterns.

################################################################################

%package network_admin
Summary:        Network Administration
Provides:       pattern() = network_admin
Provides:       pattern-icon() = pattern-web-devel
Provides:       pattern-order() = 2940
Provides:       pattern-visible()
Requires:       pattern() = basesystem
%pattern_serverfunctions
# SECTION network administration tools
Recommends:     arpwatch
Recommends:     frr
Recommends:     iftop
Recommends:     mtr
Recommends:     nagios
Recommends:     net-snmp
Recommends:     nmap
Recommends:     tcpdump
Recommends:     whois
Recommends:     wireshark
# /SECTION

%description network_admin
Tools for administering and debugging networks.

%files network_admin
%dir %{_defaultdocdir}/patterns
%{_defaultdocdir}/patterns/network_admin.txt

################################################################################

%prep

%build

%install
mkdir -p %{buildroot}/%{_defaultdocdir}/patterns
echo 'This file marks the pattern network_admin to be installed.' >%{buildroot}/%{_defaultdocdir}/patterns/network_admin.txt

%changelog
