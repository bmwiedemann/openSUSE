#
# spec file for package hh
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


Name:           hh
Version:        0.1
Release:        0
Summary:        Minimalist file-system-based XMPP client
License:        MIT
URL:            https://github.com/jubalh/hh
Source:         https://github.com/jubalh/hh/releases/download/%{version}/%{name}-%{version}.tar.gz
BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libstrophe)

%description
hh is a minimalist XMPP client inspired by ii. It maps XMPP communication
to standard Unix files and directories.

%prep
%autosetup

%build
%make_build CC="gcc" CFLAGS="%{optflags}"

%install
%make_install PREFIX=%{_prefix}

%files
%license LICENSE
%doc README.md
%{_bindir}/hh
%{_mandir}/man1/hh.1%{?ext_man}

%changelog
