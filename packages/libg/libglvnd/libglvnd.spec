#
# spec file for package libglvnd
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


%define provide_gl_headers_for_mesa 1

# Please submit bugfixes or comments via http://bugs.opensuse.org/
#
Name:           libglvnd
Version:        1.7.0
Release:        0
Summary:        The GL Vendor-Neutral Dispatch library
License:        MIT
Group:          Development/Libraries/C and C++
URL:            https://github.com/NVIDIA/libglvnd
Source:         %{url}/archive/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        baselibs.conf
Source2:        libglvnd.rpmlintrc
Source3:        libglvnd-tests-run
Patch1:         disable-glx-tests.patch
# Do not advertise the dummy EGL/GLX vendor libraries as real provides.
%global __provides_exclude_from ^%{_libexecdir}/%{name}-tests/tests/dummy/.*$
BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  python3-base
BuildRequires:  python3-xml
BuildRequires:  pkgconfig(glproto)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xext)
Provides:       libglvnd0 = %{version}-%{release}
Obsoletes:      libglvnd0 <= %{version}-%{release}
Provides:       Mesa-libGLESv1_CM1
Obsoletes:      Mesa-libGLESv1_CM1
Provides:       Mesa-libGLESv2-2
Obsoletes:      Mesa-libGLESv2-2
Requires:       Mesa-dri
%if %provide_gl_headers_for_mesa
Provides:       provide_gl_headers_for_mesa
%endif

%description
Vendor-neutral dispatch layer for arbitrating OpenGL API calls between
multiple vendors on a per-screen basis, as described by Andy Ritger's
OpenGL ABI proposal.

%package devel
Summary:        Development files for libglvnd
Group:          Development/Libraries/C and C++
Requires:       %{name} = %{version}

%description devel
Vendor-neutral dispatch layer for arbitrating OpenGL API calls between
multiple vendors on a per-screen basis, as described by Andy Ritger's
OpenGL ABI proposal. This package contains the required files for
development.

%package tests
Summary:        Upstream testsuite for %{name}
Group:          Development/Libraries/C and C++
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils

%description tests
Functional and integration tests from the %{name} sources. They run
against the installed libraries and the dummy EGL and GLX vendor
libraries from the same source. Run %{_libexecdir}/%{name}-tests/run
to test the installed package. The GLX tests are skipped when no
display is available.

%prep
%autosetup -p1
# fix env shebang to call py3 directly
sed -i -e "1s|#!.*|#!%{_bindir}/python3|" src/generate/*.py

%build
./autogen.sh
%configure \
%if 0%{?suse_version} < 1330
    --libdir=%{_prefix}/X11R6/%{_lib} \
%endif
    --disable-static \
    --disable-headers \
%if %provide_gl_headers_for_mesa
    --enable-headers \
%endif
    --disable-silent-rules
%make_build
# Build the test programs; they are installed by the tests package
%make_build check TESTS=

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print
>%{_builddir}/%{name}-%{version}/filelist.rpm
%if 0%{?suse_version} < 1330
mkdir -p %{buildroot}/%{_libdir}/pkgconfig
mv %{buildroot}%{_prefix}/X11R6/%{_lib}/pkgconfig/*.pc %{buildroot}/%{_libdir}/pkgconfig
if [ "%{_lib}" == "lib64" ]; then
  mkdir -p %{buildroot}/%{_sysconfdir}/ld.so.conf.d
  cat > %{buildroot}/%{_sysconfdir}/ld.so.conf.d/%{name}.conf << EOF
%{_prefix}/X11R6/%{_lib}
%{_prefix}/X11R6/lib
EOF
  echo "%config %{_sysconfdir}/ld.so.conf.d/%{name}.conf" >%{_builddir}/%{name}-%{version}/filelist.rpm
fi
%endif
mkdir -p %{buildroot}%{_docdir}/%{name}/pkgconfig
mv %{buildroot}/%{_libdir}/pkgconfig/{gl,egl,glesv1_cm,glesv2}.pc \
   %{buildroot}%{_docdir}/%{name}/pkgconfig
%if %provide_gl_headers_for_mesa
mkdir -p %{buildroot}%{_docdir}/%{name}/include
mv %{buildroot}/%{_includedir}/{EGL,GL,GLES,GLES2,GLES3,KHR} \
   %{buildroot}%{_docdir}/%{name}/include
%endif

# Install the upstream test programs and their dummy vendor libraries.
testsdir=%{buildroot}%{_libexecdir}/%{name}-tests/tests
mkdir -p "$testsdir/json" "$testsdir/dummy"
install -m 0755 %{SOURCE3} %{buildroot}%{_libexecdir}/%{name}-tests/run
for t in testgldispatch testgldispatchthread \
         testglxcreatecontext testglxmakecurrent testglxmakecurrent_mt \
         testglxmakecurrent_oldlink testglxgetprocaddress \
         testglxgetprocaddress_genentry testglxgetclientstr testglxqueryversion \
         testegldisplay testegldevice testegldeviceadd testeglgetprocaddress \
         testeglmakecurrent testeglerror testegldebug testeglcurrentcleanup ; do
    install -m 0755 tests/.libs/$t "$testsdir/"
done
for t in tests/test*.sh tests/eglenv.sh tests/glxenv.sh ; do
    install -m 0755 "$t" "$testsdir/"
done
for f in "$testsdir/eglenv.sh" "$testsdir/glxenv.sh" ; do
    grep -q 'tests/dummy/\.libs' "$f" || { echo "dummy path not in $f" >&2; exit 1; }
    sed -i 's|tests/dummy/\.libs|tests/dummy|' "$f"
    grep -q '^[[:space:]]*LD_LIBRARY_PATH=\$LD_LIBRARY_PATH:\$TOP_BUILDDIR/tests/dummy$' "$f" \
        || { echo "LD_LIBRARY_PATH line not in $f" >&2; exit 1; }
    sed -i 's|^\([[:space:]]*\)LD_LIBRARY_PATH=\$LD_LIBRARY_PATH:\$TOP_BUILDDIR/tests/dummy$|\1LD_LIBRARY_PATH=${LD_LIBRARY_PATH:+$LD_LIBRARY_PATH:}$TOP_BUILDDIR/tests/dummy|' "$f"
    if grep -q '^[[:space:]]*LIBRARY_PATH=\$LIBRARY_PATH:\$TOP_BUILDDIR/tests/dummy$' "$f" ; then
        sed -i 's|^\([[:space:]]*\)LIBRARY_PATH=\$LIBRARY_PATH:\$TOP_BUILDDIR/tests/dummy$|\1LIBRARY_PATH=${LIBRARY_PATH:+$LIBRARY_PATH:}$TOP_BUILDDIR/tests/dummy|' "$f"
    fi
done
install -m 0644 tests/json/*.json "$testsdir/json/"
for l in libGLX_dummy libEGL_dummy0 libEGL_dummy1 ; do
    so=$(echo tests/dummy/.libs/$l.so.0.*)
    install -m 0755 "$so" "$testsdir/dummy/$l.so.0"
done

%check
%make_build check

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files -f filelist.rpm
%doc README.md
%{_docdir}/%{name}/pkgconfig
%if %provide_gl_headers_for_mesa
%{_docdir}/%{name}/include/
%endif
%if 0%{?suse_version} < 1330
%dir %{_prefix}/X11R6
%dir %{_prefix}/X11R6/%{_lib}
%{_prefix}/X11R6/%{_lib}/lib*.so.*
%else
%{_libdir}/lib*.so.*
%endif

%files devel
%if 0%{?suse_version} < 1330
%dir %{_prefix}/X11R6
%dir %{_prefix}/X11R6/%{_lib}
%{_prefix}/X11R6/%{_lib}/lib*.so
%else
%{_libdir}/lib*.so
%endif
%{_libdir}/pkgconfig/*.pc
%{_includedir}/glvnd/

%files tests
%{_libexecdir}/%{name}-tests/

%changelog
