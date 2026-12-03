#
# spec file for package upscayl-ncnn
#
# Copyright (c) 2026 SUSE LLC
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


%define tag 20240601-103425
Name:           upscayl-ncnn
Version:        20240601
Release:        0
Summary:        Real-ESRGAN ncnn Vulkan image upscaling backend
License:        AGPL-3.0-only AND BSD-3-Clause AND MIT
URL:            https://github.com/upscayl/upscayl-ncnn
Source0:        %{url}/archive/%{tag}/upscayl-ncnn-%{tag}.tar.gz
# Models and license extracted from realesrgan-ncnn-vulkan-20220424-ubuntu.zip
# (Real-ESRGAN v0.2.5.0, sha256 e5aa6eb131234b87c0c51f82b89390f5e3e642b7b70f2b9bbe95b6a285a40c96).
# The zip also carries a prebuilt binary, which is deliberately not shipped.
Source1:        realesrgan-x4plus.bin
Source2:        realesrgan-x4plus.param
Source3:        realesrgan-x4plus-anime.bin
Source4:        realesrgan-x4plus-anime.param
Source5:        Real-ESRGAN-LICENSE
Source6:        upscayl-bin-wrapper.sh
# PATCH-FIX-OPENSUSE use-system-ncnn.patch -- build against the system ncnn and libwebp instead of git submodules
Patch0:         use-system-ncnn.patch
BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  glslang-devel
BuildRequires:  ncnn-devel
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(vulkan)
Requires:       libvulkan1

%description
Upscayl is an image upscaling backend built on the NCNN framework and the
Real-ESRGAN architecture. It uses Vulkan for acceleration and ships the
realesrgan-x4plus and realesrgan-x4plus-anime models.

%prep
%autosetup -p1 -n upscayl-ncnn-%{tag}
# CMakeLists.txt lives in src/, so copy it and its sources to the top level
cp -a src/. .
cp %{SOURCE5} Real-ESRGAN-LICENSE

%build
%cmake -DUSE_SYSTEM_NCNN=ON -DUSE_SYSTEM_WEBP=ON
%cmake_build

%install
install -Dm755 build/upscayl-bin %{buildroot}%{_libexecdir}/upscayl-ncnn/upscayl-bin
install -d %{buildroot}%{_libexecdir}/upscayl-ncnn/models
install -m644 %{SOURCE1} %{SOURCE2} %{SOURCE3} %{SOURCE4} \
    %{buildroot}%{_libexecdir}/upscayl-ncnn/models/
install -Dm755 %{SOURCE6} %{buildroot}%{_bindir}/upscayl-bin
sed -i 's|@LIBEXECDIR@|%{_libexecdir}|' %{buildroot}%{_bindir}/upscayl-bin

%files
%license LICENSE Real-ESRGAN-LICENSE
%doc README.md
%{_bindir}/upscayl-bin
%{_libexecdir}/upscayl-ncnn

%changelog
