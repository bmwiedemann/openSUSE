#
# spec file for package guile-config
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


Name:           guile-config
Version:        0.5.1
Release:        0
Summary:        Declarative command-line and configuration file handling for Guile
License:        GPL-3.0-or-later
Group:          Development/Libraries/Other
URL:            https://gitlab.com/a-sassmannshausen/guile-config
Source0:        https://gitlab.com/a-sassmannshausen/guile-config/-/archive/%{version}/%{name}-%{version}.tar.gz
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  guile-devel >= 3.0
BuildRequires:  make
BuildRequires:  pkg-config
BuildRequires:  texinfo
Requires:       guile >= 3.0
Requires(post): %{install_info_prereq}
Requires(preun):%{install_info_prereq}

%description
Guile Config is a library for Guile that provides a declarative way of
defining application configuration: command-line options, subcommands,
help and usage messages, and optional configuration files, all from a
single specification.

%prep
%autosetup -p1

%build
autoreconf -vif
%configure
%make_build

%check
%make_build check

%install
%make_install

%post
%install_info --info-dir=%{_infodir} %{_infodir}/guile-config.info.gz

%postun
%install_info_delete --info-dir=%{_infodir} %{_infodir}/guile-config.info.gz

%files
%license COPYING
%doc AUTHORS NEWS README
%{_datadir}/guile
%{_libdir}/guile
%{_infodir}/guile-config.info%{?ext_info}

%changelog
