#
# spec file for package oath-toolkit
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


%{!?_pam_moduledir: %define _pam_moduledir /%{_lib}/security}
Name:           oath-toolkit
Version:        2.6.15
Release:        0
Summary:        Toolkit for one-time password authentication systems
License:        GPL-3.0-or-later AND LGPL-2.1-or-later
Group:          Productivity/Networking/Security
URL:            https://www.nongnu.org/oath-toolkit/
#Git-Clone:     https://codeberg.org/oath-toolkit/oath-toolkit.git
Source:         https://download-mirror.savannah.gnu.org/releases/%{name}/%{name}-%{version}.tar.gz
Source1:        https://download-mirror.savannah.gnu.org/releases/%{name}/%{name}-%{version}.tar.gz.sig
Source99:       %{name}.keyring
Source100:      %{name}-tests-run
BuildRequires:  bison
BuildRequires:  gengetopt
BuildRequires:  libgcrypt-devel
BuildRequires:  libtool
BuildRequires:  pam-devel
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gtk-doc)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(xmlsec1)

%description
The OATH Toolkit makes it possible to build one-time password
authentication systems. It contains shared libraries, command line
tools and a PAM module. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238). OATH stands for Open AuTHentication, which is the
organization that specify the algorithms. For managing secret key
files, the Portable Symmetric Key Container (PSKC) format described in
RFC6030 is supported.

%package tests
Summary:        Upstream testsuite for oath-toolkit
License:        GPL-3.0-or-later AND LGPL-2.1-or-later
Requires:       %{name} = %{version}-%{release}
Requires:       %{name}-xml = %{version}-%{release}
Requires:       coreutils
Requires:       datefudge
Requires:       diffutils
Requires:       grep
Requires:       openssl
Requires:       sed
Requires:       xmlsec1
# libpskc dlopens the xmlsec crypto backend, so the soname is not in
# DT_NEEDED and needs an explicit requirement.
%if 0%{?__isa_bits} == 32
Requires:       libxmlsec1-openssl.so.1
%else
Requires:       libxmlsec1-openssl.so.1()(64bit)
%endif

%description tests
The upstream testsuite for oath-toolkit, built from the same sources as
the package. It exercises the installed oathtool and pskctool commands
and the public liboath and libpskc APIs.

Run %{_libexecdir}/oath-toolkit-tests/run to run the suite.

%package -n pam_oath
Summary:        PAM module for pluggable login authentication for OATH
License:        GPL-3.0-or-later
Group:          Productivity/Networking/Security

%description -n pam_oath
The OATH Toolkit makes it possible to build one-time password
authentication systems.

This subpackage contains a module to integrate OATH into PAM.

%package -n     liboath0
Summary:        Library for Open AuTHentication (OATH) HOTP support
License:        LGPL-2.1-or-later
Group:          System/Libraries
Requires:       %{name}-xml >= %{version}

%description -n liboath0
The OATH Toolkit makes it possible to build one-time password
authentication systems. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238).

%package        xml
Summary:        XML data files needed by liboath
License:        GPL-3.0-or-later AND LGPL-2.1-or-later
Group:          Productivity/Networking/Security
BuildArch:      noarch

%description xml
The OATH Toolkit makes it possible to build one-time password
authentication systems. It contains shared libraries, command line
tools and a PAM module. Supported technologies include the
event-based HOTP algorithm (RFC4226) and the time-based TOTP algorithm
(RFC6238). OATH stands for Open AuTHentication, which is the
organization that specify the algorithms. For managing secret key
files, the Portable Symmetric Key Container (PSKC) format described in
RFC6030 is supported.

%package -n     liboath-devel
Summary:        Development files for the Open AuTHentication (OATH) HOTP support library
License:        LGPL-2.1-or-later
Group:          Development/Libraries/C and C++
Requires:       glibc-devel
Requires:       liboath0 = %{version}

%description -n liboath-devel
The OATH Toolkit makes it possible to build one-time password
authentication systems.

This subpackage contains the header files for the HOTP/TOTP library.

%package -n     libpskc0
Summary:        Library for Portable Symmetric Key Container
License:        LGPL-2.1-or-later
Group:          System/Libraries

%description -n libpskc0
The OATH Toolkit makes it possible to build one-time password
authentication systems.

For managing secret key files, the Portable Symmetric Key Container
(PSKC) format described in RFC6030 is supported.

%package -n     libpskc-devel
Summary:        Development files for the Portable Symmetric Key Container library
License:        LGPL-2.1-or-later
Group:          Development/Libraries/C and C++
Requires:       glibc-devel
Requires:       libpskc0 = %{version}

%description -n libpskc-devel
The OATH Toolkit makes it possible to build one-time password
authentication systems.

For managing secret key files, the Portable Symmetric Key Container
(PSKC) format described in RFC6030 is supported.

This subpackage contains the headers for this library.

%prep
%setup -q -n %{name}-%{version}

%build
autoreconf -fiv
%configure  \
  --with-pam-dir=%{_pam_moduledir} \
  --with-libgcrypt \
  --disable-silent-rules \
  --disable-static
# Only SLE and openSUSE >= 15.0 are using rpm >= 4.12
# See https://en.opensuse.org/openSUSE:Build_system_recipes#automake
%if 0%{?sle_version} >= 150000
%make_build
%else
make %{?_smp_mflags}
%endif
# Build the test programs without running the suite; the installed
# tests run them later.  The empty TESTS keeps the build from testing.
make -C liboath/tests check TESTS= AM_LDFLAGS=
make -C libpskc/tests check TESTS= AM_LDFLAGS=

%install
%make_install
mv COPYING COPYING.summary
find %{buildroot} -type f -name "*.la" -delete -print

testsdir=%{buildroot}%{_libexecdir}/oath-toolkit-tests
install -d "$testsdir/liboath/tests" "$testsdir/libpskc/tests" \
    "$testsdir/libpskc/examples" "$testsdir/oathtool/tests" \
    "$testsdir/pskctool/tests"

for t in tst_basic tst_coding tst_errors tst_hotp_algo tst_hotp_validate \
         tst_totp_algo tst_totp_validate tst_usersfile tst_fopen-wx; do
    test -f "liboath/tests/.libs/$t" || { echo "missing liboath test $t" >&2; exit 1; }
    install -m 0755 "liboath/tests/.libs/$t" "$testsdir/liboath/tests/$t"
done
for t in tst_basic tst_errors tst_accessors tst_setters tst_validate \
         tst_invalidread; do
    test -f "libpskc/tests/.libs/$t" || { echo "missing libpskc test $t" >&2; exit 1; }
    install -m 0755 "libpskc/tests/.libs/$t" "$testsdir/libpskc/tests/$t"
done

install -m 0644 liboath/tests/users.oath liboath/tests/expect.oath \
    "$testsdir/liboath/tests/"
install -m 0755 liboath/tests/tst_usersfile.sh liboath/tests/tst_fopen-wx.sh \
    "$testsdir/liboath/tests/"

install -m 0644 oathtool/oathtool.h2m "$testsdir/oathtool/"
install -m 0755 oathtool/tests/tst_oathtool.sh oathtool/tests/tst_hyphen.sh \
    "$testsdir/oathtool/tests/"

install -m 0644 pskctool/pskctool.h2m "$testsdir/pskctool/"
install -m 0755 pskctool/tests/tst_*.sh "$testsdir/pskctool/tests/"
install -m 0644 pskctool/tests/*.xml pskctool/tests/*.pem \
    pskctool/tests/*.txt "$testsdir/pskctool/tests/"

install -m 0644 libpskc/examples/pskctool-h.txt libpskc/examples/pskc-hotp.xml \
    libpskc/examples/pskc-hotp-human.txt libpskc/examples/pskc-figure6-debug.txt \
    libpskc/examples/pskc-hotp-signed.xml "$testsdir/libpskc/examples/"
if grep -q '^#define USE_XMLSEC 1' libpskc/config.h; then
    echo '#define USE_XMLSEC 1' > "$testsdir/libpskc/config-h.txt"
else
    echo '#define USE_XMLSEC 0' > "$testsdir/libpskc/config-h.txt"
fi

install -m 0755 %{SOURCE100} "$testsdir/run"
grep -q '@BINDIR@' "$testsdir/run" || { echo "@BINDIR@ missing in runner" >&2; exit 1; }
grep -q '@LIBDIR@' "$testsdir/run" || { echo "@LIBDIR@ missing in runner" >&2; exit 1; }
grep -q '@DATADIR@' "$testsdir/run" || { echo "@DATADIR@ missing in runner" >&2; exit 1; }
sed -i -e 's|@BINDIR@|%{_bindir}|g' \
       -e 's|@LIBDIR@|%{_libdir}|g' \
       -e 's|@DATADIR@|%{_datadir}|g' "$testsdir/run"

%ldconfig_scriptlets -n liboath0
%ldconfig_scriptlets -n libpskc0

%files
%license COPYING.summary
%doc ChangeLog NEWS README
%{_bindir}/oathtool
%{_mandir}/man1/oathtool.*
%{_bindir}/pskctool
%{_mandir}/man1/pskctool.*

%files -n pam_oath
%doc pam_oath/README
%{_pam_moduledir}/pam_oath.so

%files -n liboath0
%{_libdir}/liboath.so.*

%files xml
%{_datadir}/xml/pskc/

%files -n liboath-devel
%{_libdir}/liboath.so
%{_includedir}/liboath/
%{_libdir}/pkgconfig/liboath.pc
%doc %{_datadir}/gtk-doc/html/liboath
%{_mandir}/man3/oath_*

%files -n libpskc0
# there's no COPYING for libpskc, but it's LGPL, like liboath
%doc libpskc/README
%{_libdir}/libpskc.so.*

%files -n libpskc-devel
%{_libdir}/libpskc.so
%{_includedir}/pskc/
%{_libdir}/pkgconfig/libpskc.pc
%doc %{_datadir}/gtk-doc/html/libpskc
%{_mandir}/man3/pskc_*

%files tests
%{_libexecdir}/oath-toolkit-tests/

%changelog
