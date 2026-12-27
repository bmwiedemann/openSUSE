#
# spec file for package openjpeg2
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


%define library_name  libopenjp2-7
%define base_version 2.5
Name:           openjpeg2
Version:        2.5.4
Release:        0
Summary:        Opensource JPEG 2000 Codec Implementation
License:        BSD-2-Clause
Group:          Productivity/Graphics/Other
URL:            https://www.openjpeg.org/
Source0:        https://github.com/uclouvain/openjpeg/archive/v%{version}.tar.gz#/openjpeg-%{version}.tar.gz
Source1:        baselibs.conf
Source2:        openjpeg2-tests-run
Patch01:        openjpeg2-cve-2023-39327-limit-iterations.patch
BuildRequires:  cmake > 3.5
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  libjbig-devel
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(lcms2)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(liblzma)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libtiff-4)
BuildRequires:  pkgconfig(libzstd)
%{?suse_build_hwcaps_libs}

%description
The OpenJPEG library is an open-source JPEG 2000 codec written in C language.
It has been developed in order to promote the use of JPEG 2000, the new
still-image compression standard from the Joint Photographic Experts Group
(JPEG).

This package provides the codec executables.

%package -n %{library_name}
Summary:        Opensource JPEG 2000 Codec Implementation
Group:          System/Libraries

%description -n %{library_name}
The OpenJPEG library is an open-source JPEG 2000 codec written in C language.
It has been developed in order to promote the use of JPEG 2000, the new
still-image compression standard from the Joint Photographic Experts Group
(JPEG).

%package        devel
Summary:        Development files for %{name}
Group:          Development/Libraries/Other
Requires:       %{library_name} = %{version}
Requires:       %{name} = %{version}
Recommends:     %{name}-devel-doc

%description    devel
The OpenJPEG library is an open-source JPEG 2000 codec written in C language.
It has been developed in order to promote the use of JPEG 2000, the new
still-image compression standard from the Joint Photographic Experts Group
(JPEG).

This package provides the development files for %{name}.

%package        devel-doc
Summary:        API documentation for %{name}
Group:          Documentation/HTML
Recommends:     %{library_name} = %{version}
Recommends:     %{name} = %{version}
BuildArch:      noarch

%description    devel-doc
The OpenJPEG library is an open-source JPEG 2000 codec written in C language.

This package provides the API documentation for %{name}.

%package        tests
Summary:        Upstream testsuite for %{name}
Group:          Development/Tools/Other
Requires:       coreutils
Requires:       sed

%description    tests
The self-contained functional tests from the OpenJPEG source tree.
They exercise the installed libopenjp2 encoder and decoder API.
Run %{_libexecdir}/%{name}-tests/run to execute them.

%prep
%autosetup -n openjpeg-%{version} -p1

# do not embed timestamps into html documentation
sed -i 's|^HTML_TIMESTAMP[ =].*$|HTML_TIMESTAMP = NO|' doc/Doxyfile.dox.cmake.in

# ensure no bundled libraries are used, but keep thirdparty/CMakeLists.txt
for d in thirdparty/*; do
    [ -d "$d" ] && rm -rf "$d"
done

%build
%cmake \
  -DBUILD_SHARED_LIBS=ON \
  -DBUILD_CODEC=ON \
  -DBUILD_JPIP=OFF \
  -DBUILD_JPWL=OFF \
  -DBUILD_MJ2=OFF \
  -DBUILD_TESTING=ON \
  -DBUILD_DOC=ON \
  -DBUILD_THIRDPARTY=OFF \
  -DCMAKE_SKIP_BUILD_RPATH=ON \
  -DCMAKE_INSTALL_LIB_DIR=%{_lib} \
  -DCMAKE_INSTALL_DOC_DIR=share/doc/packages/%{name}-devel-doc

%cmake_build all doc

%install
%cmake_install

install -d %{buildroot}%{_libexecdir}/%{name}-tests/bin
for t in test_tile_encoder test_tile_decoder test_decode_area \
         j2k_random_tile_access; do
    test -x %{_builddir}/openjpeg-%{version}/build/bin/$t || \
        { echo "missing test binary: $t" >&2; exit 1; }
    install -m 0755 %{_builddir}/openjpeg-%{version}/build/bin/$t \
        %{buildroot}%{_libexecdir}/%{name}-tests/bin/
done
run=%{buildroot}%{_libexecdir}/%{name}-tests/run
install -m 0755 %{SOURCE2} "$run"
grep -q '@LIBDIR@' "$run" || \
    { echo "openjpeg2-tests-run: missing @LIBDIR@ placeholder" >&2; exit 1; }
sed -i 's|@LIBDIR@|%{_libdir}|g' "$run"

%if 0%{?suse_version} == 1500 && 0%{?sle_version} > 0 && 0%{?sle_version} <= 150500
# Work around a bug by cmake installing docs into the wrong directory:
mkdir -p %{buildroot}%{_defaultdocdir}
mv %{buildroot}/usr/share/doc/openjpeg %{buildroot}%{_defaultdocdir}/%{name}
%endif
%fdupes %{buildroot}%{_defaultdocdir}

%post -n %{library_name} -p /sbin/ldconfig
%postun -n %{library_name} -p /sbin/ldconfig

%files
%license LICENSE
%{_bindir}/opj_*
%{_mandir}/man1/opj_*.1%{?ext_man}

%files -n %{library_name}
%{_libdir}/libopenjp2.so.*

%files devel
%{_includedir}/openjpeg-%{base_version}/
%{_libdir}/libopenjp2.so
%{_libdir}/pkgconfig/libopenjp2.pc
%{_libdir}/cmake/openjpeg-2.5/
%{_mandir}/man3/libopenjp2.3%{?ext_man}

%files devel-doc
%license LICENSE
%doc AUTHORS.md CHANGELOG.md NEWS.md README.md THANKS.md
%dir %{_defaultdocdir}/%{name}
%doc %{_defaultdocdir}/%{name}/html

%files tests
%license LICENSE
%{_libexecdir}/%{name}-tests/

%changelog
