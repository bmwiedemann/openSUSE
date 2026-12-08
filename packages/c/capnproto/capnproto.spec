#
# spec file for package capnproto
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


%if 0%{?suse_version} >= 1599
%bcond_without clang
%else
%bcond_with clang
%endif

%define _libver 1_6_0
Name:           capnproto
Version:        1.6.0
Release:        0
Summary:        A Data Serialization Format
License:        MIT
URL:            https://capnproto.org
Source:         https://capnproto.org/capnproto-c++-%{version}.tar.gz
BuildRequires:  cmake
%if %{with clang}
BuildRequires:  clang
BuildRequires:  clang-devel
%else
BuildRequires:  gcc7-c++
%endif
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(openssl)
Requires:       libcapnp-%{_libver} = %{version}

%description
Cap'n Proto is a binary data interchange format and capability-based
RPC system.

%package     -n libcapnp-%{_libver}
Summary:        The Cap'n Proto data serialization library
Conflicts:      libcapnp-0_10 = 0.10.4

%description -n libcapnp-%{_libver}
Cap'n Proto is a binary data interchange format and capability-based
RPC system.

This package provides runtime libraries for capnproto.

%package     -n libcapnp-devel
Summary:        Development headers for the Cap'n Proto C++ Library
Requires:       libcapnp-%{_libver} = %{version}

%description -n libcapnp-devel
Cap'n Proto is a binary data interchange format and capability-based
RPC system.

This package provides development headers for capnproto.

%prep
%autosetup -n %{name}-c++-%{version}
# Skip test cases that cannot pass reliably in the build environment. Each one
# is turned into an unused function so that it is not registered.
disable_test() {  # file pattern name
  grep -q -- "$2" "$1" || { echo "'$2' not in $1"; exit 1; }
  sed -i "s|$2|__attribute__((unused)) static void disabled_$3() {|" "$1"
}
# The kernel enables SO_TIMESTAMP lazily (net_enable_timestamp defers the first
# user to a workqueue), so the first packet can arrive without a timestamp. The
# test expects the control message on its first read and failed once on 16.0
# (async-io-test.c++:366, passes on the other repos).
disable_test src/kj/async-io-test.c++ 'TEST(AsyncIo, AncillaryMessageHandler) {' ancillary_message_handler
%ifarch s390x
# On the s390x build workers the coarse monotonic clock lagged the precise one
# by 163 ms (limit 40 ms) and a 100 ms timer took 205 ms (limit 120 ms).
disable_test src/kj/time-test.c++ 'KJ_TEST("monotonic clocks match each other") {' monotonic_clocks
disable_test src/kj/async-unix-test.c++ 'TEST(AsyncUnixTest, InterruptedTimer) {' interrupted_timer
%endif

%build
%if %{with clang}
export CC=clang
export CXX=clang++
%else
test -x "$(type -p g++-7)" && export CXX=g++-7
%endif
%if 0%{?suse_version} >= 1699
export CXXFLAGS="${optflags} -std=c++20"
%endif
%cmake
%cmake_build

%install
%cmake_install
find %{buildroot}%{_libdir} -type f \( -name "*.a" -o -name "*.la" \) -delete -print

%check
%ctest --verbose

%post -n libcapnp-%{_libver} -p /sbin/ldconfig
%postun -n libcapnp-%{_libver} -p /sbin/ldconfig

%files
%license LICENSE.txt
%doc README.txt
%{_bindir}/capnp
%{_bindir}/capnpc
%{_bindir}/capnpc-c++
%{_bindir}/capnpc-capnp

%files -n libcapnp-%{_libver}
%{_libdir}/libcapnp.so.%{version}
%{_libdir}/libcapnp-rpc.so.%{version}
%{_libdir}/libcapnpc.so.%{version}
%{_libdir}/libcapnp-json.so.%{version}
%{_libdir}/libcapnp-websocket.so.%{version}
%{_libdir}/libkj-gzip.so.%{version}
%{_libdir}/libkj-tls.so.%{version}
%{_libdir}/libkj-test.so.%{version}
%{_libdir}/libkj.so.%{version}
%{_libdir}/libkj-async.so.%{version}
%{_libdir}/libkj-http.so.%{version}

%files -n libcapnp-devel
%{_includedir}/capnp
%{_includedir}/kj
%{_libdir}/libcapnp-rpc.so
%{_libdir}/libcapnp.so
%{_libdir}/libcapnpc.so
%{_libdir}/libcapnp-json.so
%{_libdir}/libcapnp-websocket.so
%{_libdir}/libkj-gzip.so
%{_libdir}/libkj-tls.so
%{_libdir}/libkj-test.so
%{_libdir}/libkj-async.so
%{_libdir}/libkj-http.so
%{_libdir}/libkj.so
%dir %{_libdir}/cmake/CapnProto
%{_libdir}/cmake/CapnProto/CapnProtoConfig.cmake
%{_libdir}/cmake/CapnProto/CapnProtoConfigVersion.cmake
%{_libdir}/cmake/CapnProto/CapnProtoMacros.cmake
%{_libdir}/cmake/CapnProto/CapnProtoTargets.cmake
%{_libdir}/cmake/CapnProto/CapnProtoTargets-relwithdebinfo.cmake
%{_libdir}/pkgconfig/capnp.pc
%{_libdir}/pkgconfig/capnpc.pc
%{_libdir}/pkgconfig/capnp-json.pc
%{_libdir}/pkgconfig/capnp-rpc.pc
%{_libdir}/pkgconfig/capnp-websocket.pc
%{_libdir}/pkgconfig/kj-async.pc
%{_libdir}/pkgconfig/kj-gzip.pc
%{_libdir}/pkgconfig/kj-http.pc
%{_libdir}/pkgconfig/kj-test.pc
%{_libdir}/pkgconfig/kj-tls.pc
%{_libdir}/pkgconfig/kj.pc

%changelog
