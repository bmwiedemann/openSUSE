#
# spec file for package fontconfig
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


Name:           fontconfig
%define lname   libfontconfig1
Version:        2.18.4
Release:        0
Summary:        Library for Font Configuration
License:        MIT
Group:          System/Libraries
URL:            https://www.freedesktop.org/wiki/Software/fontconfig/
Source0:        https://gitlab.freedesktop.org/fontconfig/fontconfig/-/archive/%{version}/fontconfig-%{version}.tar.bz2
Source4:        baselibs.conf
Source5:        local.conf
Source6:        fontconfig-tests-run
Patch1:         skip-network-test.patch
Patch2:         fontconfig-autoconf269.patch
BuildRequires:  automake >= 1.11
BuildRequires:  gperf
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  python3-base
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(json-c)
BuildRequires:  pkgconfig(uuid)
Provides:       ipa-fonts-config = 003.02
Obsoletes:      ipa-fonts-config < 003.02
Provides:       IPA-fonts-config = 003.02
Obsoletes:      IPA-fonts-config < 003.02

%description
Fontconfig is a library for configuring and customizing font access. It
contains two essential modules: the configuration module, which builds
an internal configuration from XML files, and the matching module,
which accepts font patterns and returns the nearest matching font.

%lang_package

%package -n %{lname}
Summary:        Library for font configuration
Group:          System/Libraries
Requires:       %{name}

%description -n %{lname}
Fontconfig is a library for configuring and customizing font access. It
contains two essential modules: the configuration module, which builds
an internal configuration from XML files, and the matching module,
which accepts font patterns and returns the nearest matching font.

%package doc
Summary:        Documentation for fontconfig
Group:          Documentation/Other
BuildArch:      noarch
Obsoletes:      %{name}-devel-doc

%description doc
Extended documentation for the fontconfig library.

%package devel
Summary:        Header files for fontconfig
Group:          Development/Libraries/C and C++
Requires:       %{lname} = %{version}
Requires:       gettext-devel
Requires:       glibc-devel
Requires:       pkgconfig(freetype2)

%description devel
This package countains all include files, libraries, configuration
files needed for compiling applications which use the fontconfig
library.

%package tests
Summary:        Upstream pytest testsuite for fontconfig
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       python3-pytest
Requires:       sed

%description tests
The upstream pytest testsuite for fontconfig. Run
%{_libexecdir}/fontconfig-tests/run to test the installed fontconfig
tools and library.

%prep
%autosetup -p1
# use suse-specific doc path:
find -name \*.1 -o -name \*.sgml -exec sed -i -e 's/usr\/share\/doc\/fontconfig/usr\/share\/doc\/packages\/fontconfig/g' {} +
autoreconf -fi

%build
# We don't want to rebuild the docs, but we want to install the included ones.
export HASDOCBOOK=no
%configure \
        --docdir=%{_docdir}/%{name} \
        --disable-silent-rules \
        --with-arch=%{_host_cpu} \
        --disable-static \
  	--disable-libxml2 \
  	--with-add-fonts=%{_prefix}/X11R6/lib/X11/fonts,/opt/kde3/share/fonts,%{_prefix}/local/share/fonts
make %{?_smp_mflags}
# Build test-conf with the installed test data path compiled in, so the
# installed pytest suite can find the scenario files.
%{__cc} %{optflags} -g0 -I. -Isrc \
        -DSRCDIR="\"%{_libexecdir}/fontconfig-tests/test\"" \
        test/test-conf.c -o test-conf-install \
        -Lsrc/.libs -lfontconfig $(pkg-config --cflags --libs json-c) -lm
%{__strip} --strip-unneeded test-conf-install

%check
export MALLOC_CHECK_=2
make %{?_smp_mflags} check
unset MALLOC_CHECK_

%install
%make_install
find %{buildroot} -type f -name "*.la" -delete -print
# package /etc/fonts/conf.avail for compatibility reasons
mkdir %{buildroot}%{_sysconfdir}/fonts/conf.avail
install -m 644 conf.d/README %{buildroot}%{_sysconfdir}/fonts/conf.d
install -m 644 %{SOURCE5} %{buildroot}%{_sysconfdir}/fonts
# tune links in conf.d
pushd %{buildroot}%{_sysconfdir}/fonts/conf.d
    mv 50-user.conf 56-user.conf
    rm 51-local.conf
    ln -s ../local.conf 55-local.conf
    # leave place for 60-family-prefer.conf from fonts-config
    mv 60-latin.conf 61-latin.conf
popd
# let fontconfig create the directory at runtime
rm -r %{buildroot}%{_localstatedir}
mkdir -p %{buildroot}/%{_docdir}/%{name}
%find_lang %{name}
%find_lang %{name}-conf

# Install the upstream pytest testsuite
testsdir=%{buildroot}%{_libexecdir}/fontconfig-tests
install -d %{buildroot}%{_libexecdir}/fontconfig-tests/test/fctest
install -d %{buildroot}%{_libexecdir}/fontconfig-tests/conf.d
install -d %{buildroot}%{_libexecdir}/fontconfig-tests/builddir/fc-lang
install -d %{buildroot}%{_libexecdir}/fontconfig-tests/builddir/test
install -m 0755 %{SOURCE6} %{buildroot}%{_libexecdir}/fontconfig-tests/run
install -m 0644 test/test_*.py test/pytest.ini $testsdir/test/
install -m 0644 test/fctest/__init__.py $testsdir/test/fctest/
install -m 0644 test/4x6.pcf test/8x16.pcf \
        test/broken_cff_major.otf test/no_family_name.ttf \
        test/no_family_name_serif.ttf \
        test/test-*.json test/test-*.conf $testsdir/test/
install -m 0644 conf.d/*.conf $testsdir/conf.d/
# Shipped as .txt so rpmlint does not treat the generated header as a
# development file; the runner copies it to fclang.h for the tests.
install -m 0644 fc-lang/fclang.h $testsdir/builddir/fc-lang/fclang.h.txt
install -m 0644 test/out.expected $testsdir/builddir/test/
install -m 0755 test-conf-install $testsdir/builddir/test/test-conf
for f in test_fontations_ft_query.py test_glob_cwd.py test_glob_home.py \
         test_issue431.py test_issue547.py; do
    sed -i '1s|^#!.*|#!/usr/bin/python3|' $testsdir/test/$f
    chmod 0755 $testsdir/test/$f
done

%post   -n %{lname} -p /sbin/ldconfig
%postun -n %{lname} -p /sbin/ldconfig

%files
%license COPYING
%{_bindir}/*
%dir %{_sysconfdir}/fonts
%dir %{_sysconfdir}/fonts/conf.d
# packaging /etc/fonts/conf.avail for compatibility reasons
%dir %{_sysconfdir}/fonts/conf.avail
%config %{_sysconfdir}/fonts/fonts.conf
%config %{_sysconfdir}/fonts/conf.d/*.conf
%config(noreplace) %{_sysconfdir}/fonts/local.conf
%{_sysconfdir}/fonts/conf.d/README
%dir %{_datadir}/%{name}
%dir %{_datadir}/%{name}/conf.avail
%{_datadir}/%{name}/conf.avail/*.conf
%dir %{_datadir}/xml/%{name}
%{_datadir}/xml/%{name}/fonts.dtd
%ghost %dir %attr(755,root,root) /var/cache/fontconfig

%files lang -f %{name}.lang -f %{name}-conf.lang

%files doc
%doc AUTHORS NEWS README.md
%dir %{_docdir}/%{name}

%files devel
%{_libdir}/pkgconfig/fontconfig.pc
%{_libdir}/libfontconfig.so
%{_includedir}/fontconfig/
%dir %{_datadir}/gettext/its/
%{_datadir}/gettext/its/fontconfig.*

%files -n %{lname}
%{_libdir}/libfontconfig.so.*

%files tests
%license COPYING
%{_libexecdir}/fontconfig-tests

%changelog
