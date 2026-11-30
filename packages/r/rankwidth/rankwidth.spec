#
# spec file for package rankwidth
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


Name:           rankwidth
Version:        0.10
Release:        0
Summary:        A program that calculates rank-width and rank-decompositions
License:        GPL-2.0-or-later
URL:            https://sourceforge.net/projects/rankwidth/
Source0:        https://downloads.sourceforge.net/project/rankwidth/rw-%{version}.tar.gz
BuildRequires:  binutils
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(igraph)
Requires:       librw0 = %{version}

%description
rw is a program that calculates rank-width and rank-decompositions.
It is based on ideas from "Computing rank-width exactly" by Sang-il Oum,
"Sopra una formula numerica" by Ernesto Pascal, "Generation of a Vector
from the Lexicographical Index" by B.P. Buckles and M. Lybanon and
"Fast additions on masked integers" by Michael D. Adams and David S. Wise.

%package -n librw-devel
Summary:        Development files for %{name}
Requires:       librw0 = %{version}
Provides:       %{name}-devel = %{version}

%description -n librw-devel
Development files and header files for the rankwidth library.

%package -n librw0
Summary:        Library files for %{name}

%description -n librw0
Shared library for calculating rank-width and rank-decompositions.

%prep
%autosetup -n rw-%{version}

%build
%configure --disable-static
%make_build

%check
%make_build check

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print

%ldconfig_scriptlets -n librw0

%files
%license COPYING
%doc NEWS
%{_bindir}/rw
%{_datadir}/doc/rw

%files -n librw0
%{_libdir}/librw.so.0*

%files -n librw-devel
%{_includedir}/rw.h
%{_libdir}/librw.so

%changelog
