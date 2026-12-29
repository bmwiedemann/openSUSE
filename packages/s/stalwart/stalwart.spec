#
# spec file for package stalwart
#
# Copyright (c) 2025 SUSE LLC and contributors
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

%define pkg_home %{_sharedstatedir}/%{name}
%global rust_version 1.98

%if 0%{?suse_version} >= 1600 && 0%{?is_opensuse}
%bcond_without mold
%else
%bcond_with    mold
%endif

# rustc passes -nodefaultlibs to clang++, which prevents clang++ from adding
# GCC's private lib dir to mold's search path. On Leap 16.0+ and SLE 15.7+ (GCC 14+),
# libstdc++.so lives in /usr/lib64/gcc/<ver>/<arch>/ rather than /usr/lib64/,
# so mold cannot find it. Resolve the path at spec evaluation time.
%if 0%{?sle_version} == 150700 || 0%{?suse_version} >= 1600
%global gcc_libdir %(g++ -print-file-name=libstdc++.so 2>/dev/null | sed 's|/libstdc++.so$||' | grep -v '^libstdc++' || echo /usr/lib64)
%global build_rustflags_link_extra -L%{gcc_libdir}
%endif

%if %{with mold}
%global build_rustflags_link_fuse_ld %{_bindir}/mold
%else
%global build_rustflags_link_fuse_ld %{_bindir}/ld.lld
%endif

%global build_rustflags "-C" "linker=clang++" "-C" "debuginfo=1" "-C" "incremental=false" "-C" "strip=none" "-A" "warnings" "-C" "link-arg='-fuse-ld=%{build_rustflags_link_fuse_ld} -latomic -Wl,-z,relro,-z,now,-zstack-size=8388608 %{?build_rustflags_link_extra}'"

Name:           stalwart
Version:        1.3.2
Release:        0
Summary:        Secure, scalable mail & collaboration server
License:        AGPL-3.0-only
URL:            https://stalw.art/
Source0:        %{name}-%{version}.tar.gz
Source1:        vendor.tar.zst
Source2:        system-user-stalwart.conf
Source3:        stalwart.default
Source4:        prepare.sh
%if %{with mold}
BuildRequires:  mold
%else
BuildRequires:  lld
%endif
BuildRequires:  cargo-packaging
#BuildRequires:  libclang13
#BuildRequires:  libstdc++-devel
BuildRequires:  clang
BuildRequires:  gcc-c++
BuildRequires:  python3
%if "%{?rust_version}" != ""
# workaround for:
# zypper in cargo1.79 cargo cargo-packaging
# Problem: 1: the to be installed cargo-1.81.0-150500.27.21.1.x86_64 obsoletes 'cargo1.79' provided by the to be installed cargo1.79-1.79.0-150500.11.3.1.x86_64
#   Solution 1: do not install cargo1.79-1.79.0-150500.11.3.1.x86_64
#   Solution 2: do not install cargo-1.81.0-150500.27.21.1.x86_64
#
#!BuildIgnore: cargo
BuildRequires:  cargo%{rust_version}
BuildRequires:  rust%{rust_version}
%else
BuildRequires:  cargo
BuildRequires:  rust
%endif
BuildRequires:  systemd-rpm-macros
ExclusiveArch:  %{rust_tier1_arches}
Requires:       system-user-%{name} = %{version}

%description
All-in-one Mail & Collaboration server.
It supports a number of protocols, including
IMAP, JMAP, SMTP, CalDAV, CardDAV, WebDAV.

%package -n system-user-%{name}
Summary:        System user and group %{name}
BuildArch:      noarch
BuildRequires:  sysuser-tools
%sysusers_requires

%description -n system-user-%{name}
System user for use by Stalwart.

%prep
%autosetup -a1 -p1

%build
# Switch from fat LTO to thin LTO to fix undefined symbol errors on pub statics (rust-lang/rust#142752)
sed -i 's/lto = true/lto = "thin"/' Cargo.toml
export CARGO_PROFILE_RELEASE_LTO="thin"
sed -i -e 's|__PATH__%{_sysconfdir}/config|%{_sysconfdir}/stalwart/config|g' -e 's|__PATH__|/usr|g' resources/systemd/stalwart-mail.service
sed -i -e 's|\(\[Service\]\)|\1\nEnvironmentFile=/etc/default/stalwart|' resources/systemd/stalwart-mail.service
%{cargo_build} \
  -p stalwart --no-default-features --features 'sqlite postgres mysql rocks s3 redis azure nats'

%sysusers_generate_pre %{SOURCE2} stalwart system-user-stalwart.conf

%install
install -d -m755 %{buildroot}%{_sysconfdir}/%{name}
install -Dm755 -t %{buildroot}%{_bindir} target/release/stalwart
install -Dm644 -t %{buildroot}%{_unitdir} resources/systemd/stalwart-mail.service
install -Dm644 %{SOURCE2} %{buildroot}%{_sysusersdir}/system-user-stalwart.conf
install -Dm644 %{SOURCE3} %{buildroot}%{_sysconfdir}/default/stalwart

%check

%pre -f stalwart.pre
%service_add_pre stalwart-mail.service

%post
%service_add_post stalwart-mail.service

%preun
%service_del_preun stalwart-mail.service

%postun
%service_del_postun stalwart-mail.service

%files
%license LICENSES/AGPL-3.0-only.txt
%doc README.md CHANGELOG.md
%{_bindir}/stalwart
%{_unitdir}/stalwart-mail.service
%dir %{_sysconfdir}/stalwart
%dir %{_sysconfdir}/default
%attr(0600,root,root) %config(noreplace) %{_sysconfdir}/default/stalwart

%files -n system-user-%{name}
%{_sysusersdir}/system-user-%{name}.conf

%changelog
