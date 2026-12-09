#
# spec file for package guile-websocket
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


Name:           guile-websocket
Version:        0.3.0
Release:        0
Summary:        WebSocket server and client for Guile
License:        LGPL-3.0-or-later
Group:          Development/Libraries/Other
URL:            https://dthompson.us/projects/guile-websocket.html
Source0:        https://files.dthompson.us/releases/%{name}/%{name}-%{version}.tar.gz
BuildRequires:  guile-gnutls
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(guile-3.0)
Requires:       guile >= 3.0
Requires:       guile-gnutls

# Only Guile modules and compiled .go files, nothing to debug
%define debug_package %{nil}

%description
Guile-websocket provides an implementation of the WebSocket protocol
as defined by RFC 6455.

%prep
%autosetup -p1

%build
%configure
# Sequential build for reproducible .go files (boo#1102408)
make GUILE_AUTO_COMPILE=0

%install
%make_install

%check
make GUILE_AUTO_COMPILE=0 check

%files
%license COPYING
%doc README
%dir %{_datadir}/guile/site/3.0/web
%{_datadir}/guile/site/3.0/web/socket.scm
%{_datadir}/guile/site/3.0/web/socket/
%dir %{_libdir}/guile/3.0/site-ccache/web
%{_libdir}/guile/3.0/site-ccache/web/socket.go
%{_libdir}/guile/3.0/site-ccache/web/socket/

%changelog
