#
# spec file for package guile-fibers
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2023 Jonathan Brielmaier <jbrielmaier@opensuse.org>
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


Name:           guile-fibers
Version:        2.0.0
Release:        0
Summary:        Concurrent ML-like concurrency for Guile
License:        LGPL-3.0-or-later
Group:          Development/Libraries/Other
URL:            https://codeberg.org/guile/fibers
Source0:        https://codeberg.org/guile/fibers/archive/v%{version}.tar.gz#/fibers-%{version}.tar.gz
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  gcc
BuildRequires:  guile-devel >= 3.0
BuildRequires:  libtool
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  texinfo
Requires:       guile >= 3.0

%description
Fibers is a Guile library that implements a lightweight concurrency
facility, inspired by systems like Concurrent ML, Go, and Erlang. A fiber
is a lightweight thread-like abstraction. Systems built with Fibers can
scale up to millions of concurrent fibers, tens of thousands of concurrent
socket connections, and many parallel cores. The library also provides
Concurrent ML-like channels for communication between fibers.

%prep
%autosetup -n fibers

%build
./autogen.sh
%configure --disable-static
# do sequential build for reproducible .go files = https://issues.guix.gnu.org/issue/20272 - boo#1102408
make

%install
%make_install
find %{buildroot} -type f -name '*.la' -delete -print

%check
make check

%files
%license COPYING COPYING.LESSER
%doc AUTHORS NEWS README.md
%dir %{_datadir}/guile/site/3.0
%{_datadir}/guile/site/3.0/fibers.scm
%{_datadir}/guile/site/3.0/fibers
%{_datadir}/guile/site/3.0/web
%dir %{_libdir}/guile/3.0/site-ccache
%{_libdir}/guile/3.0/site-ccache/fibers.go
%{_libdir}/guile/3.0/site-ccache/fibers
%{_libdir}/guile/3.0/site-ccache/web
%{_libdir}/guile/3.0/extensions/fibers-*.so*
%{_infodir}/fibers.info%{?ext_info}

%changelog
