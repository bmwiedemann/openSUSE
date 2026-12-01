#
# spec file for package libjodycode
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


%global _lto_cflags %{_lto_cflags} -ffat-lto-objects
%define c_lib   libjodycode4
Name:           libjodycode
Version:        4.3
Release:        0
Summary:        Shared code used by several utilities written by Jody Bruchon
License:        MIT
Group:          Development/Libraries/C and C++
URL:            https://codeberg.org/jbruchon/libjodycode
Source0:        https://codeberg.org/jbruchon/libjodycode/archive/v%{version}.tar.gz
# PATCH-FIX-UPSTREAM -- mvetter@suse.com -- https://github.com/jbruchon/libjodycode/pull/1
Patch0:         libjodycode-include-errno.patch
BuildRequires:  gcc
BuildRequires:  make

%description
libjodycode is a software code library containing code shared among several of the programs written by Jody Bruchon such as imagepile, jdupes, winregfs, and zeromerge. These shared pieces of code were copied between each program as they were updated. As the number of programs increased and keeping these pieces of code synced became more annoying, the decision was made to combine all of them into a single reusable shared library.

%package -n libjodycode-devel
Summary:        Development files for libjodycode
Group:          Development/Libraries/C and C++
Requires:       %{c_lib} = %{version}

%description -n libjodycode-devel
Development files and headers for libjodycode

%package -n %{c_lib}
Summary:        Shared code used by several utilities written by Jody Bruchon
Group:          System/Libraries

%description -n %{c_lib}
libjodycode is a software code library containing code shared among several of the programs written by Jody Bruchon such as imagepile, jdupes, winregfs, and zeromerge. These shared pieces of code were copied between each program as they were updated. As the number of programs increased and keeping these pieces of code synced became more annoying, the decision was made to combine all of them into a single reusable shared library.

%prep
%autosetup -p1 -n %{name}

%build
%make_build

%install
%make_install PREFIX="%{_prefix}" LIB_DIR="%{_libdir}"

%post -n %{c_lib} -p /sbin/ldconfig
%postun -n %{c_lib} -p /sbin/ldconfig

%files -n %{c_lib}
%license LICENSE.txt
%{_libdir}/libjodycode.so.*

%files -n libjodycode-devel
%doc CHANGES.txt README.md
%{_includedir}/libjodycode.h
%{_libdir}/libjodycode.so
%{_mandir}/man3/libjodycode.3%{?ext_man}
%{_libdir}/libjodycode.a

%changelog
