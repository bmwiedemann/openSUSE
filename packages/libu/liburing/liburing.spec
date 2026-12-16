#
# spec file for package liburing
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2026 Andreas Stieger <Andreas.Stieger@gmx.de>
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


%global _buildshell /bin/bash
%define lname   liburing2
# The installed runner mirrors the Factory check-time TEST_EXCLUDE list, so
# the -tests subpackage is built only where that list is valid (Factory
# x86_64). The SLE/16.x phase adapts it to the other codestreams.
%ifarch x86_64
%if 0%{?suse_version} >= 1699 && !0%{?debug_build} && !0%{?asan_build}
%bcond_without tests
%else
%bcond_with tests
%endif
%else
%bcond_with tests
%endif
Name:           liburing
Version:        2.15
Release:        0
Summary:        Linux-native io_uring I/O access library
License:        (GPL-2.0-only AND LGPL-2.1-or-later) OR MIT
Group:          Development/Libraries/C and C++
URL:            https://github.com/axboe/liburing
Source0:        https://brick.kernel.dk/snaps/%{name}-%{version}.tar.gz
Source1:        https://brick.kernel.dk/snaps/%{name}-%{version}.tar.gz.asc
Source2:        https://git.kernel.org/pub/scm/docs/kernel/pgpkeys.git/plain/keys/F7D358FB2971E0A6.asc#/%{name}.keyring
Source3:        run
Source4:        test-exclude.sh
Patch0:         0001-test-waitid-accept-ETIME-for-a-fired-linked-timeout.patch
Patch1:         0001-test-sqpoll-disable-exit-pass-real-output-pointers-t.patch
BuildRequires:  bash
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig
BuildRequires:  procps
# Kernel part has landed in 5.1
Conflicts:      kernel < 5.1

%description
Provides native async IO for the Linux kernel, in a fast and efficient
manner, for both buffered and O_DIRECT.

%package -n %{lname}
Summary:        Linux-native io_uring I/O access library
Group:          Development/Libraries/C and C++

%description -n %{lname}
Provides native async IO for the Linux kernel, in a fast and efficient
manner, for both buffered and O_DIRECT.

%package -n liburing-ffi2
Summary:        io_uring I/O access library for non-C/C++ languages
Group:          Development/Libraries/C and C++

%description -n liburing-ffi2
Foreign function interface for liburing, offering non-C/C++ language
integration.

%package devel
Summary:        Development files for Linux-native io_uring I/O access library
Group:          Development/Libraries/C and C++
# SLE/Leap 15.4+ retain liburing-devel for the inherited 0.6 API. The v2 API is:
Provides:       %{lname}-devel = %{version}
Requires:       %{lname} = %{version}
Requires:       pkgconfig

%description devel
This package provides header files to include and libraries to link with
for the Linux-native io_uring.

%if %{with tests}
%package tests
Summary:        Upstream testsuite for liburing
Group:          Development/Libraries/C and C++
# rpm records the interpreter and soname deps, not the commands the shipped
# scripts call, so list the tools the scripts use.
Requires:       coreutils
Requires:       grep
Requires:       sed
Requires:       %{lname} = %{version}-%{release}

%description tests
This package provides the upstream liburing io_uring test programs and the
runner for them, built from the same sources as liburing2. Run
/usr/libexec/liburing-tests/run to test io_uring against the running kernel.
%endif

%prep
%autosetup -p1

%build
# not autotools, so configure macro doesn't work
%set_build_flags
%ifarch %{ix86}
# Otherwise 32-bit x86 fails with: undefined reference to `__stack_chk_fail_local'
export CFLAGS="%{optflags} -fno-stack-protector"
export CPPFLAGS="%{optflags} -fno-stack-protector"
%endif
./configure --prefix=%{_prefix} \
            --includedir=%{_includedir} \
            --libdir=%{_libdir} \
            --libdevdir=%{_libdir} \
            --mandir=%{_mandir} \
            --datadir=%{_datadir}
%make_build -C src
%if %{with tests}
%make_build -C test
%endif

%check
# the tests terribly (and randomly!) fail on non-x86
%ifarch x86_64
# io_uring syscalls not supported as of qemu 7.0.0 and would test the host
# kernel anyway not the target kernel..
%if !0%{?qemu_user_space_build}
# The exclusion list lives in test-exclude.sh, shared with the installed run.
. %{SOURCE4}
# Nested instead of elif, rpm older than 4.15 (SLE 15) does not know elif.
%if 0%{?suse_version} < 1600
declare -a TEST_EXCLUDE=( "${!TEST_EXCLUDE_15[@]}" )
%else
%if 0%{?suse_version} < 1699
declare -a TEST_EXCLUDE=( "${!TEST_EXCLUDE_16[@]}" )
%else
declare -a TEST_EXCLUDE=( "${!TEST_EXCLUDE_TW[@]}" )
%endif
%endif

echo "TEST_EXCLUDE=\"${TEST_EXCLUDE[@]}\"" > test/config.local
%make_build runtests
%endif
%endif

%install
%make_install
rm -v %{buildroot}%{_libdir}/%{name}*.a

%if %{with tests}
%make_build -C test install datadir=%{buildroot}%{_datadir}
install -d -m 0755 %{buildroot}%{_libexecdir}/liburing-tests/bin
mv %{buildroot}%{_datadir}/liburing-test/*.t %{buildroot}%{_libexecdir}/liburing-tests/bin/
mv %{buildroot}%{_datadir}/liburing-test/runtests*.sh %{buildroot}%{_libexecdir}/liburing-tests/
rmdir %{buildroot}%{_datadir}/liburing-test
# The upstream install rule ships exactly test_targets from test/Makefile.
# Fail loudly if the installed set differs, so an upstream rename or a lost
# install rule cannot silently shrink the payload.
test_targets=$(make -C test -s --no-print-directory \
    --eval='print-test-targets: ; @echo $(test_targets)' print-test-targets)
for f in $test_targets; do
  [ -e "%{buildroot}%{_libexecdir}/liburing-tests/bin/$f" ] || {
    echo "missing test target $f in the installed set" >&2; exit 1; }
done
for f in %{buildroot}%{_libexecdir}/liburing-tests/bin/*.t; do
  b=${f##*/}
  printf '%s\n' $test_targets | grep -qx "$b" || {
    echo "unexpected installed test $b" >&2; exit 1; }
done
for f in %{buildroot}%{_libexecdir}/liburing-tests/runtests*.sh; do
  grep -q '^#!/usr/bin/env bash$' "$f" || { echo "unexpected shebang in $f" >&2; exit 1; }
  sed -i '1s|^#!/usr/bin/env bash$|#!/usr/bin/bash|' "$f"
done
install -m 0755 %{SOURCE3} %{buildroot}%{_libexecdir}/liburing-tests/run
install -m 0644 %{SOURCE4} %{buildroot}%{_libexecdir}/liburing-tests/test-exclude.sh
%endif

%fdupes %{buildroot}/%{_mandir}/

%ldconfig_scriptlets -n %{lname}
%ldconfig_scriptlets -n liburing-ffi2

%files -n %{lname}
%{_libdir}/liburing.so.*
%license COPYING COPYING.GPL LICENSE

%files -n liburing-ffi2
%license COPYING COPYING.GPL LICENSE
%{_libdir}/liburing-ffi.so.2{,.*}

%if %{with tests}
%files tests
%license COPYING COPYING.GPL LICENSE
%doc README
%dir %{_libexecdir}/liburing-tests
%dir %{_libexecdir}/liburing-tests/bin
%{_libexecdir}/liburing-tests/bin/*
%{_libexecdir}/liburing-tests/runtests.sh
%{_libexecdir}/liburing-tests/runtests-loop.sh
%{_libexecdir}/liburing-tests/run
%{_libexecdir}/liburing-tests/test-exclude.sh
%endif

%files devel
%license COPYING COPYING.GPL LICENSE
%doc README
%{_includedir}/liburing/
%{_includedir}/liburing.h
%{_libdir}/liburing.so
%{_libdir}/liburing-ffi.so
%{_libdir}/pkgconfig/*
%{_mandir}/man2/*2%{?ext_man}
%{_mandir}/man3/*3%{?ext_man}
%{_mandir}/man7/*7%{?ext_man}

%changelog
