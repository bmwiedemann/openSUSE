#
# spec file for package luajit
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

%define abi_ver 5.1
%define so_ver 2
%define lib_ver 5_1-%{so_ver}
%define major 2.1
%define minor 20261023
%define upstream 1792727891
Name:           luajit
Version:        %{major}.%{minor}
%if 0%{?suse_version} > 1500
%bcond_without libalternatives
%else
%bcond_with libalternatives
%endif
Release:        0
Summary:        JIT compiler for Lua language
License:        MIT
URL:            https://github.com/openresty/luajit2
Source0:        https://github.com/openresty/luajit2/archive/refs/tags/v%{major}-%{minor}.tar.gz#/luajit2-%{major}-%{minor}.tar.gz
Source1:        baselibs.conf
# PATCH-FEATURE-UPSTREAM riscv64-support.patch gh#openresty/luajit2!236 mcepl@suse.com
# Add support for Riscv64 CPU
Patch0:         riscv64-support.patch
# PATCH-FEATURE-UPSTREAM loong64-support.patch mcepl@suse.com
# From https://salsa.debian.org/lua-team/luajit/-/raw/debian/latest/debian/patches/0004_support_loong64.patch#/loong64-support.patch
# Add support for loong64 CPU
Patch1:         loong64-support.patch
# PATCH-FIX-UPSTREAM ppc64-cont-dispatch-static-base.patch gh#openresty/luajit2!282 mcepl@suse.com
# Load lj_vm_asm_begin from static dispatch table in cont_dispatch on PPC64
# (gh#openresty/luajit2#281)
Patch2:         ppc64-cont-dispatch-static-base.patch
BuildRequires:  pkgconfig
BuildRequires:  lua-macros
Requires:       lib%{name}-%{lib_ver} = %{version}
Provides:       lua51-luajit = %{version}-%{release}
Obsoletes:      lua51-luajit < %{version}
Provides:       moonjit = %{version}-%{release}
Obsoletes:      moonjit < %{version}
Provides:       lua = %{version}-%{release}
Provides:       Lua(API) = %{major}
Provides:       lua51
%if %{with libalternatives}
BuildRequires:  alts
BuildRequires:  lua-interpreter
Requires:       alts
Requires:       lua-interpreter
%else
Requires(post): update-alternatives
Requires(postun): update-alternatives
%endif

# SLFO 16.x (suse_version 1610-1698) does not package
# perl(Test::LongString) yet; tests are off there until it is added.
%if 0%{?suse_version} < 1610 || 0%{?suse_version} >= 1699
BuildRequires:  perl(IPC::Run3)
BuildRequires:  perl(Test::Base)
BuildRequires:  perl(Test::LongString)
%endif

%description
A Just-In-Time Compiler for Lua language.

%package -n lib%{name}-%{lib_ver}
Summary:        Library for LuaJIT2 compiler
Provides:       lib%{name}-%{lib_ver} = %{version}
%ifarch aarch64 x86_64 ppc64 ppc64le s390x riscv64
Provides:       liblua.so.5.1()(64bit)
%else
Provides:       liblua.so.5.1
%endif

%description -n lib%{name}-%{lib_ver}
Libraries to use LuaJIT2 compiler.

%package devel
Summary:        Devel files for %{name}
Requires:       %{name} = %{version}
Requires:       lib%{name}-%{lib_ver} = %{version}
Requires: 	lua-macros
Conflicts:      lua-devel
Provides:       moonjit-devel = %{version}-%{release}
Obsoletes:      moonjit-devel < %{version}
Provides:       libluajit-devel = %{version}-%{release}
Provides:       lua-devel = %{version}
Provides:       Lua(devel) = %{abi_ver}
Provides:       pkgconfig(lua) = %{version}

%description devel
Devel files for %{name} package.

%prep
%autosetup -p1 -n luajit2-%{major}-%{minor}

%build
%make_build %{?_make_output_sync} \
	Q= \
	DYNAMIC_CC="cc -fPIC" \
	LDCONFIG="true" \
	TARGET_AR="ar rcus" \
	TARGET_STRIP=: \
	PREFIX=%{_prefix} \
	MULTILIB=%{_lib} \
	CFLAGS="%{optflags}"

%install
%make_install \
	DYNAMIC_CC="cc -fPIC" \
	LDCONFIG="true" \
	TARGET_AR="ar rcus" \
	TARGET_STRIP=: \
	PREFIX=%{_prefix} \
	MULTILIB=%{_lib}

# remove static lib, not needed
rm %{buildroot}%{_libdir}/*.a

# Create runnable binary
ln -sf %{_bindir}/luajit-%{major}.%{upstream} %{buildroot}%{_bindir}/luajit
%if %{with libalternatives}
# alternatives - create configuration file
mkdir -p %{buildroot}%{_datadir}/libalternatives/lua
cat > %{buildroot}%{_datadir}/libalternatives/lua/52.conf <<EOF
binary=%{_bindir}/luajit
man=luajit
EOF
%else
# update-alternatives
mkdir -p %{buildroot}%{_sysconfdir}/alternatives
touch "%{buildroot}%{_sysconfdir}/alternatives/%{name}"
ln -sf "%{_sysconfdir}/alternatives/%{name}" "%{buildroot}%{_bindir}/%{name}"
touch "%{buildroot}%{_sysconfdir}/alternatives/%{name}.1%{ext_man}"
ln -sf "%{_sysconfdir}/alternatives/%{name}.1%{ext_man}" \
    "%{buildroot}%{_mandir}/man1/%{name}.1%{ext_man}"
%endif

# Compat link with older unprefixed library and with soname 0 from deb/etc
chmod +x %{buildroot}%{_libdir}/*
ln -s libluajit-%{abi_ver}.so.%{so_ver} \
	%{buildroot}%{_libdir}/liblua%{abi_ver}.so.%{abi_ver}.%{so_ver}
ln -s libluajit-%{abi_ver}.so.%{so_ver} \
	%{buildroot}%{_libdir}/liblua%{abi_ver}.%{so_ver}.so
ln -s %{_libdir}/liblua%{abi_ver}.%{so_ver}.so \
    %{buildroot}%{_libdir}/liblua.so
ln -s luajit.pc %{buildroot}%{_libdir}/pkgconfig/lua.pc

%if %{without libalternatives}
%post
%{_sbindir}/update-alternatives --install                                                 \
            %{_bindir}/lua            lua       %{_bindir}/lua%{abi_ver}         52 \
    --slave %{_mandir}/man1/lua.1%{ext_man}  lua.1%{ext_man}  %{_mandir}/man1/lua%{abi_ver}.1%{ext_man}

%postun
if [ "$1" = 0 ] ; then
    %{_sbindir}/update-alternatives --remove lua %{_bindir}/lua%{abi_ver}
fi
%endif

%check
# t/ is a Perl/TAP suite (Test::Base); prove is the runner upstream CI uses.
export LUA_INIT="package.path='%{_builddir}/luajit2-%{major}-%{minor}/src/?.lua;'..package.path"
export PATH="%{_builddir}/luajit2-%{major}-%{minor}/src:$PATH"
%if 0%{?suse_version} >= 1610 && 0%{?suse_version} < 1699
# SLFO 16.x does not package perl(Test::LongString) yet; tests stay off
# until it is added.
%else
%ifarch s390x %{power64}
# s390x and 64-bit PowerPC have no JIT backend (LJ_ARCH_NOJIT); only the
# interpreter test can run.
prove t/isarr-interp.t
%else
%if 0%{?__isa_bits} == 32
# t/exdata*.t hardcode 64-bit pointer values.
rm -f t/exdata.t t/exdata2.t
%endif
prove t/
%endif
# Regression test for PPC64 cont_dispatch SIGILL with active debug.sethook
luajit -e 'debug.sethook(function() end, "l"); local t = setmetatable({}, { __index = function() return 42 end }); assert(t.x == 42)'
%endif

%ldconfig_scriptlets -n lib%{name}-%{lib_ver}

%files
%{_bindir}/%{name}-%{major}.%{upstream}
%{_bindir}/%{name}
%{_datadir}/%{name}-%{major}
%dir %{_libdir}/lua
%dir %{_libdir}/lua/%{abi_ver}
%dir %{_datadir}/lua
%dir %{_datadir}/lua/%{abi_ver}
%{_mandir}/man1/%{name}.1%{?ext_man}
%if %{with libalternatives}
%{_datadir}/libalternatives/lua/52.conf
%else
# alternatives
%{_bindir}/lua
%{_mandir}/man1/lua.1%{?ext_man}
%ghost %{_sysconfdir}/alternatives/lua
%ghost %{_sysconfdir}/alternatives/lua.1%{ext_man}
%endif

%files -n lib%{name}-%{lib_ver}
%{_libdir}/lib%{name}-%{abi_ver}.so.%{so_ver}
%{_libdir}/lib%{name}-%{abi_ver}.so.%{major}.%{upstream}

%files devel
%{_includedir}/luajit-%{major}
%{_libdir}/libluajit-%{abi_ver}.so
%{_libdir}/liblua.so
%{_libdir}/liblua%{abi_ver}.%{so_ver}.so
%{_libdir}/liblua%{abi_ver}.so.%{abi_ver}.%{so_ver}
%{_libdir}/pkgconfig/luajit.pc
%{_libdir}/pkgconfig/lua.pc

%changelog
