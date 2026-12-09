#
# spec file for package ryzen_smu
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

# Please submit bugfixes or comments via http://bugs.opensuse.org/
#

%if 0%{?suse_version} >= 1550 || 0%{?sle_version} >= 150400
%define compress_modules zstd
%else
%define compress_modules xz
%endif

Name:           ryzen_smu
Version:        20260815.gd298366
Release:        0
Summary:        A driver that exposes access to the SMU for AMD Ryzen processors
License:        GPL-2.0-only
Group:          System/Monitoring
URL:            https://github.com/amkillam/ryzen_smu
Source0:        %{name}-%{version}.tar.gz
Source1:        preamble
BuildRequires:  %{kernel_module_package_buildreqs}
%if 0%{?suse_version} >= 1699
BuildRequires:  kernel-syms-longterm
%endif
BuildRequires:  gcc
BuildRequires:  pesign-obs-integration
BuildRequires:  zstd
ExclusiveArch:  x86_64
%kernel_module_package -p %{_sourcedir}/preamble

%description
Ryzen SMU is a kernel driver that exposes access to the System
Management Unit (SMU) for certain AMD Ryzen processors.

%package KMP
Summary:        Ryzen SMU kernel modules
Group:          System/Kernel

%description KMP
The Linux Kernel Module Package for Ryzen SMU.

%package tools
Summary:        Ryzen SMU userspace sensor
Group:          System/Monitoring
Requires:       %{name}-kmp
Provides:       monitor_cpu

%description tools
Ryzen SMU userspace sensor.

%prep
%autosetup -p1
# Fix directory strcuture to support 'regular' kernel module build workflow
chmod -R a-x+X .
set -- *
mkdir source
mv "$@" source/
mkdir obj

%build
for flavor in %{flavors_to_build}; do
  rm -rf obj/$flavor
  cp -r source obj/$flavor
  %make_build -C %{kernel_source $flavor} modules M=$PWD/obj/$flavor
done

# build monitor_cpu
%make_build -C source/userspace CFLAGS="%{optflags}"

%install
export BRP_PESIGN_FILES="*.ko"
export BRP_PESIGN_COMPRESS_MODULE=%{compress_modules}
export INSTALL_MOD_PATH=%{buildroot}
export INSTALL_MOD_DIR=%{kernel_module_package_moddir}/%{name}
for flavor in %{flavors_to_build}; do
  make V=1 -C %{kernel_source $flavor} modules_install M=$PWD/obj/$flavor
done

install -d %{buildroot}%{_modulesloaddir}
echo "%{name}" > %{buildroot}%{_modulesloaddir}/%{name}.conf

# install monitor_cpu
install -Dm 0755 source/userspace/monitor_cpu %{buildroot}%{_bindir}/monitor_cpu

%files
%license source/LICENSE
%doc source/README.md
%{_modulesloaddir}/%{name}.conf

%files tools
%{_bindir}/monitor_cpu

%changelog
