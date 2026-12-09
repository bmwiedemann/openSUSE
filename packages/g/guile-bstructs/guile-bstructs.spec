#
# spec file for package guile-bstructs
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


Name:           guile-bstructs
Version:        0.2.0
Release:        0
Summary:        Efficient binary structures for Guile
License:        Apache-2.0
Group:          Development/Libraries/Other
URL:            https://dthompson.us/projects/guile-bstructs.html
# Upstream publishes no 0.2.0 release tarball; generated from the v0.2.0 git tag by _service
Source0:        %{name}-%{version}.tar.gz
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  guile-devel >= 3.0
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  texinfo
Requires:       guile >= 3.0

%description
Guile-bstructs provides an efficient implementation of low-level binary
structures for Guile Scheme, inspired by Chez Scheme's ftypes.

%prep
%autosetup

%build
./bootstrap
%configure
# sequential build for reproducible .go files (boo#1102408)
make

%install
%make_install

%check
make check

%files
%license COPYING
%doc README.md
%dir %{_datadir}/guile/site/3.0
%{_datadir}/guile/site/3.0/bstructs.scm
%dir %{_libdir}/guile/3.0/site-ccache
%{_libdir}/guile/3.0/site-ccache/bstructs.go
%{_infodir}/guile-bstructs.info%{?ext_info}

%changelog
