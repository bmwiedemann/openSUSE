#
# spec file for package android-tools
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


%if 0%{?suse_version} < 1699
%bcond_without  bundled_corrosion
%else
%bcond_with     bundled_corrosion
%endif

Name:           android-tools
Version:        37.0.1
Release:        0
Summary:        Android platform tools
License:        Apache-2.0 AND MIT AND GPL-2.0-only
# https://developer.android.com/tools/releases/platform-tools
URL:            https://github.com/nmeum/android-tools
Source0:        %{url}/releases/download/%{version}/%{name}-%{version}.tar.xz
Source1:        vendor.tar.zst
BuildRequires:  cargo
BuildRequires:  clang
BuildRequires:  cmake >= 3.12
BuildRequires:  llvm-gold
BuildRequires:  ninja
BuildRequires:  pkgconfig
BuildRequires:  python-rpm-macros
BuildRequires:  python3-base
BuildRequires:  zstd
BuildRequires:  pkgconfig(fmt) >= 11.0.2
BuildRequires:  pkgconfig(gtest)
BuildRequires:  pkgconfig(libbrotlicommon)
BuildRequires:  pkgconfig(liblz4)
BuildRequires:  pkgconfig(libpcre2-8)
BuildRequires:  pkgconfig(libunwind-generic)
BuildRequires:  pkgconfig(libusb-1.0) >= 1.0.28
BuildRequires:  pkgconfig(libzstd)
BuildRequires:  pkgconfig(protobuf) >= 21
BuildRequires:  pkgconfig(zlib)
%if %{without bundled_corrosion}
BuildRequires:  cmake(Corrosion) >= 0.6.1
%endif
Requires:       python3-base
Suggests:       %{name}-mkbootimg
Suggests:       %{name}-partition
Suggests:       android-udev-rules
Provides:       %{name}-bash-completion = %{version}
Obsoletes:      %{name}-bash-completion < %{version}
Provides:       %{name}-python3 = %{version}
Obsoletes:      %{name}-python3 < %{version}
Provides:       adb = 1.0.41
Provides:       avbtool = 1.4.0
Provides:       sload_f2fs = 1.16.0
Provides:       bundled(boringssl) = 0.20260614.825a42a
ExcludeArch:    ppc ppc64 s390x

%description
Android SDK Platform-Tools is a component for the Android SDK.
It includes tools that interface with the Android platform.

%package mkbootimg
Summary:        Android boot.img manipulation tools
Requires:       %{name} = %{version}
BuildArch:      noarch

%description mkbootimg
This package contains the Android boot.img manipulation tools.

%package partition
Summary:        Android dynamic partition tools
Requires:       %{name} = %{version}

%description partition
This package contains the Android dynamic partition tools.

%prep
%autosetup -a1 -p1

# fix empty adb man page title
%define man_date %(LC_ALL=C date -u -d@$SOURCE_DATE_EPOCH '+%%B %%Y')
sed -e 's/^\.TH .*/.TH ADB "1" "%{man_date}" "%{name} %{version}" "User Commands"/' \
    -i vendor/adb/docs/user/adb.1

%build
%define __builder ninja
%cmake \
	-DANDROID_TOOLS_ADB_ENABLE_MDNS=ON \
%if %{with bundled_corrosion}
	-DANDROID_TOOLS_USE_BUNDLED_CORROSION=ON \
%endif
	-DBUILD_SHARED_LIBS=OFF \
	-DCMAKE_C_COMPILER=clang \
	-DCMAKE_CXX_COMPILER=clang++ \
%ifarch %{ix86}
	-DOPENSSL_NO_ASM=ON \
%endif
	%{nil}
%cmake_build

# create specpart with "Provides: bundled(rust-crate:_name_) = x.y.z"
# (based in part on fedora's %%cargo_vendor_manifest)
pushd ../vendor/adb/client/adbmdns
CARGO_HOME=.cargo cargo tree --workspace --offline --edges normal,build \
	--no-dedupe --all-features --prefix none --format "{p}" \
	| grep -v "$(pwd)" | sed -e "s: (proc-macro)::" | sort -u \
	| sed -E -e 's/^(.*) v(.*)$/Provides: bundled(rust-crate:\1) =\n\2/' \
	| sed -e '1n;s/-/_/g;n' | sed -e 'N;s/\n/ /' | tee rust-crate.specpart
test -d "%{?specpartsdir}" && cp -p rust-crate.specpart %{specpartsdir}
popd

%install
%cmake_install

# fix link
ln -sf %{_datadir}/%{name}/mkbootimg/mkbootimg.py %{buildroot}%{_bindir}/mkbootimg

%python3_fix_shebang
%python3_fix_shebang_path %{buildroot}%{_datadir}/%{name}/mkbootimg/*
%python3_fix_shebang_path %{buildroot}%{_datadir}/%{name}/mkbootimg/gki/*

%check
# call some tools, e.g. to test python3 compatibility
export PATH=%{buildroot}%{_bindir}:$PATH
export PYTHONDONTWRITEBYTECODE=1
adb --version
fastboot --version
avbtool version
mkbootimg --help

%files
%license LICENSE vendor/e2fsprogs/NOTICE
%doc README.md
%{_bindir}/adb
%{_bindir}/append2simg
%{_bindir}/avbtool
%{_bindir}/e2fsdroid
%{_bindir}/ext2simg
%{_bindir}/fastboot
%{_bindir}/img2simg
%{_bindir}/make_f2fs
%{_bindir}/mke2fs.android
%{_bindir}/simg2img
%{_bindir}/sload_f2fs
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/completions
%dir %{_datadir}/bash-completion
%dir %{_datadir}/bash-completion/completions
%{_datadir}/bash-completion/completions/adb
%{_datadir}/bash-completion/completions/fastboot
%dir %{_datadir}/zsh
%dir %{_datadir}/zsh/site-functions
# prefer the _adb that comes with zsh
%exclude %{_datadir}/zsh/site-functions/_adb
%{_datadir}/zsh/site-functions/_fastboot
%{_mandir}/man1/adb.1%{?ext_man}

%files mkbootimg
%license LICENSE
%{_bindir}/{mk,repack_,unpack_}bootimg
%{_bindir}/mkdtboimg
%dir %{_datadir}/%{name}
%{_datadir}/%{name}/mkbootimg

%files partition
%license LICENSE
%doc vendor/extras/partition_tools/README.md
%{_bindir}/lp{add,dump,flash,make,unpack}

%changelog
