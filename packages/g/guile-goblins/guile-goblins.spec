#
# spec file for package guile-goblins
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


Name:           guile-goblins
Version:        0.18.0
Release:        0
Summary:        Distributed object programming environment for Guile
License:        Apache-2.0
Group:          Development/Libraries/Other
URL:            https://spritely.institute/goblins/
Source0:        https://spritely.institute/files/releases/%{name}/%{name}-%{version}.tar.gz
Source1:        https://spritely.institute/files/releases/%{name}/%{name}-%{version}.tar.gz.asc
# Spritely Institute release signing key, 8085BCD78872E3C2C7C0989AFF7D5804C637D1EB
Source2:        %{name}.keyring
BuildRequires:  guile-bstructs
BuildRequires:  guile-devel >= 3.0
BuildRequires:  guile-fibers >= 1.0.0
BuildRequires:  guile-gnutls >= 3.7.14
BuildRequires:  guile-websocket >= 0.2.0
BuildRequires:  makeinfo
BuildRequires:  pkgconfig
Requires:       guile >= 3.0
Requires:       guile-bstructs
Requires:       guile-fibers >= 1.0.0
Requires:       guile-gnutls >= 3.7.14
Requires:       guile-websocket >= 0.2.0

# Only Guile modules and compiled .go files, nothing to debug
%define debug_package %{nil}

%description
Guile Goblins is the Guile version of Spritely Goblins, a transactional,
distributed programming environment following object capability
security designs. Goblins allows cooperation between networked programs
in a mutually suspicious network through OCapN, the Object Capability
Network, including programs written in other Goblins implementations.

%prep
%autosetup -p1

%build
%configure
# Sequential build for reproducible .go files (boo#1102408)
make GUILE_AUTO_COMPILE=0

%install
%make_install
rm -f %{buildroot}%{_infodir}/dir

%check
make GUILE_AUTO_COMPILE=0 check

%files
%license COPYING
%doc AUTHORS NEWS README
%{_datadir}/guile/site/3.0/goblins.scm
%{_datadir}/guile/site/3.0/goblins/
%{_libdir}/guile/3.0/site-ccache/goblins.go
%{_libdir}/guile/3.0/site-ccache/goblins/
%{_infodir}/goblins.info%{?ext_info}
%dir %{_infodir}/images
%{_infodir}/images/questie-lamport-diagram.png

%changelog
