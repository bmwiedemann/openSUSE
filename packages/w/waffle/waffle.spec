#
# spec file for package waffle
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


%define _majorVersion 1
%define _minorVersion 0
%define libname lib%{name}-%{_majorVersion}-%{_minorVersion}
Name:           waffle
Version:        1.8.3
Release:        0
Summary:        C library defering selection of GL API and window system until runtime
License:        BSD-2-Clause
Group:          Development/Libraries/X11
URL:            https://people.freedesktop.org/~chadversary/waffle/index.html
Source0:        https://waffle.freedesktop.org/files/release/%{name}-%{version}/%{name}-%{version}.tar.xz
Source1:        waffle-tests.run
Patch0:         waffle-tests-rpath.patch
BuildRequires:  cmake
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(cmocka)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(libdrm)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(wayland-client) >= 1.10
BuildRequires:  pkgconfig(wayland-egl) >= 9.1
BuildRequires:  pkgconfig(wayland-protocols) >= 1.12
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xcb)

%description
Waffle is a C library that allows deferring the selection of GL API
and window system until runtime. For example, on Linux, Waffle enables
an application to select X11/EGL with an OpenGL 3.3 core profile, Wayland
with OpenGL ES2, and other window system / API combinations.

Waffle's immediate goal is to enable Piglit, Mesa's OpenGL test suite, to test
multiple GL flavors.

%package -n %{libname}
Summary:        C library defering selection of GL API and window system until runtime
Group:          System/Libraries
Requires:       %{name}

%description -n %{libname}
Waffle is a C library that allows deferring the selection of GL API
and window system until runtime. For example, on Linux, Waffle enables
an application to select X11/EGL with an OpenGL 3.3 core profile, Wayland
with OpenGL ES2, and other window system / API combinations.

Waffle's immediate goal is to enable Piglit, Mesa's OpenGL test suite, to test
multiple GL flavors.

%package devel
Summary:        Libraries, includes and more to develop Waffle applications
Group:          Development/Libraries/X11
Requires:       %{libname} = %{version}

%description devel
Devel files for the waffle C library. Libraries, includes and more to
develop Waffle applications.

%package tests
Summary:        Upstream testsuite for waffle
Group:          Development/Libraries/X11
Requires:       %{name} = %{version}-%{release}
Requires:       Mesa
Requires:       coreutils
Requires:       gawk
Requires:       grep

%description tests
The upstream waffle functional tests (gl_basic_test). They render a
small window with each GL backend that works in the current environment
and verify the pixels, against the installed library. Run
%{_libexecdir}/waffle-tests/run to test the installed package. Platforms
that need a display, a Wayland compositor or a DRM device are reported
as named skips when unavailable.

%prep
%autosetup -p1

%build
%meson -Dbuild-tests=true
%meson_build

%check
%meson_test --suite core

%install
%meson_install

# The functional test binary is built by -Dbuild-tests=true but upstream
# does not install it. Install the real ELF and the runner beside it.
test -x %{_vpath_builddir}/tests/functional/gl_basic_test || {
    echo "gl_basic_test was not built" >&2
    exit 1
}
install -d %{buildroot}%{_libexecdir}/waffle-tests/bin
install -m 0755 %{_vpath_builddir}/tests/functional/gl_basic_test \
    %{buildroot}%{_libexecdir}/waffle-tests/bin/gl_basic_test
install -Dm 0755 %{SOURCE1} %{buildroot}%{_libexecdir}/waffle-tests/run
grep -q '@LIBDIR@' %{buildroot}%{_libexecdir}/waffle-tests/run || {
    echo "LIBDIR placeholder missing from the tests runner" >&2
    exit 1
}
sed -i 's|@LIBDIR@|%{_libdir}|' %{buildroot}%{_libexecdir}/waffle-tests/run
grep -q '@BINDIR@' %{buildroot}%{_libexecdir}/waffle-tests/run || {
    echo "BINDIR placeholder missing from the tests runner" >&2
    exit 1
}
sed -i 's|@BINDIR@|%{_bindir}|' %{buildroot}%{_libexecdir}/waffle-tests/run

mv %{buildroot}/%{_datadir}/doc/waffle1 .
%fdupes waffle1/

%post -n %{libname} -p /sbin/ldconfig
%postun -n %{libname} -p /sbin/ldconfig

%files
%doc waffle1/*.txt
%doc waffle1/*.md
%doc waffle1/release-notes/
%{_bindir}/wflinfo
%{_datadir}/bash-completion/completions/wflinfo
%{_datadir}/zsh/site-functions/_wflinfo

%files -n %{libname}
%{_libdir}/libwaffle-1.so.*

%files devel
%{_libdir}/libwaffle-1.so
%doc waffle1/examples/
%dir %{_includedir}/waffle-%{_majorVersion}
%dir %{_libdir}/cmake/Waffle
%{_includedir}/waffle-%{_majorVersion}/*.h
%{_libdir}/cmake/Waffle/WaffleConfig.cmake
%{_libdir}/cmake/Waffle/WaffleConfigVersion.cmake
%{_libdir}/pkgconfig/waffle-%{_majorVersion}.pc

%files tests
%{_libexecdir}/waffle-tests/

%changelog
