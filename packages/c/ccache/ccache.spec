#
# spec file for package ccache
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2025 Andreas Stieger <Andreas.Stieger@gmx.de>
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


# Build with hiredis by default only on TW
%if %{?suse_version} >= 1699
%bcond_without hiredis
%else
%bcond_with hiredis
%endif
# Run tests only on TW
%if %{?suse_version} >= 1699
%bcond_without test
%else
%bcond_with test
%endif
Name:           ccache
Version:        4.14.4
Release:        0
Summary:        A Fast C/C++ Compiler Cache
License:        GPL-3.0-or-later
URL:            https://ccache.dev/
Source0:        https://github.com/ccache/ccache/releases/download/v%{version}/ccache-%{version}.tar.xz
Source2:        %{name}.keyring
# PATCH-OPENSUSE 0001-doc-do-not-install-html-and-md-docs.patch jslaby@suse.com -- docs ship as adoc/md sources, html is never built
Patch2:         0001-doc-do-not-install-html-and-md-docs.patch
BuildRequires:  cmake >= 3.18
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  cmake(fmt) >= 8.0.0
BuildRequires:  pkgconfig(libxxhash) >= 0.8.0
BuildRequires:  pkgconfig(libzstd) >= 1.3.4
BuildRequires:  rubygem(asciidoctor)
Provides:       distcc:%{_bindir}/ccache
%if %{?suse_version} > 1600
# There is a cycle: rust1.95/blake3/hwloc/nvidia-settings/libwebp/Mesa:drivers
#BuildRequires:  cmake(blake3)
%endif
%if %{?suse_version} > 1500
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  cmake(httplib) >= 0.10.6
# SLE15 requires gcc11 for std::filesystem
%else
BuildRequires:  gcc11
BuildRequires:  gcc11-PIE
BuildRequires:  gcc11-c++
%endif
%if %{with hiredis}
BuildRequires:  pkgconfig(hiredis) >= 0.13.3
%endif
%if %{with test}
BuildRequires:  pkgconfig(doctest) >= 2.4.6
%endif

%description
ccache is a compiler cache. It speeds up recompilation by caching the
result of previous compilations and detecting when the same compilation is
being done again. Supported languages are C, C++, Objective-C and
Objective-C++.

%prep
%autosetup -p1

%build
%define __builder ninja
%if %{?suse_version} < 1600
export CC=gcc-11 CXX=g++-11
%endif
%cmake \
  -DFETCHCONTENT_FULLY_DISCONNECTED=ON \
%if %{without test}
  -DENABLE_TESTING=OFF \
%endif
%if !%{with hiredis}
  -DREDIS_STORAGE_BACKEND=OFF \
%endif
%{nil}
%cmake_build
%make_build doc

%install
%cmake_install

# create the compat symlinks into /usr/libdir/ccache
mkdir -p %{buildroot}/%{_libdir}/%{name}
cd %{buildroot}/%{_libdir}/%{name}
ln -sf ../../bin/%{name} gcc
ln -sf ../../bin/%{name} g++
ln -sf ../../bin/%{name} gcc-objc
ln -sf ../../bin/%{name} gfortran
# do the same for clang
ln -sf ../../bin/%{name} clang
ln -sf ../../bin/%{name} clang++
# and regular cc
ln -sf ../../bin/%{name} cc
ln -sf ../../bin/%{name} c++
# and for nvidia cuda
ln -sf ../../bin/%{name} nvcc

%check
%if %{with test}
for dir in build/test build/unittest; do
  pushd $dir
  # running the test with multiple threads will make tests fail
  %{__ctest} --output-on-failure --force-new-ctest-process -j1
  popd
done
%endif

%files
%license LICENSE.adoc GPL-3.0.txt
%doc doc/authors.adoc doc/manual.adoc doc/news.adoc README.md
%{_bindir}/%{name}
%{_libdir}/%{name}
%{_mandir}/man1/%{name}.1%{?ext_man}

%changelog
