#
# spec file for package ioquake3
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


# Some arch have no VM (aarch64, ...)
%define arch_with_vm  %{ix86} x86_64 ppc ppc64 armv7l armv7hl
Name:           ioquake3
Version:        1.36+git.20261215
Release:        0
Summary:        Quake III
License:        GPL-2.0-or-later
Group:          Amusements/Games/3D/Shoot
URL:            https://ioquake3.org
Source:         %{name}-%{version}.tar
Source1:        %{name}.desktop
BuildRequires:  cmake >= 3.25
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libjpeg)
BuildRequires:  pkgconfig(ogg)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(opus)
BuildRequires:  pkgconfig(opusfile)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(vorbisfile)
BuildRequires:  pkgconfig(zlib)
ExcludeArch:    armv6l armv6hl

%package devel
Summary:        Quake III
Group:          Development/Tools/Building

%description
Quake III first person shooter. This package only includes the binary
files, you still need the data files from the original Quake III CD or
the Demo.

%description devel
Quake III development tools for creating mods: q3lcc, q3rcc, q3cpp,
q3asm

%prep
%autosetup -p1

%build
# also used by the separately configured QVM tools
export CFLAGS="%{optflags}"
%cmake \
%ifnarch %{arch_with_vm}
	-DBUILD_GAME_QVMS=OFF \
%endif
	-DCMAKE_INSTALL_PREFIX=%{_prefix}/lib/ioquake3 \
	-DPRODUCT_VERSION=%{version} \
	-DUSE_INTERNAL_LIBS=OFF
%cmake_build

%install
%cmake_install
q3dir=%{buildroot}%{_prefix}/lib/ioquake3
install -d -m 755 $q3dir/demoq3
pushd $q3dir/demoq3
ln -s ../baseq3/*.so .
popd

# icons and start scripts
install -d -m 755 %{buildroot}%{_bindir}
install -D -m 644 misc/quake3.png %{buildroot}%{_datadir}/pixmaps/quake3.png
install -D -m 644 misc/quake3.svg %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/quake3.svg
install -D -m 644 %{SOURCE1} %{buildroot}%{_datadir}/applications/ioquake3.desktop
install -D -m 644 misc/linux/org.ioquake3.ioquake3.metainfo.xml %{buildroot}%{_datadir}/metainfo/org.ioquake3.ioquake3.metainfo.xml

cat > %{buildroot}%{_bindir}/ioquake3 <<'EOF'
#!/bin/sh
exec %{_prefix}/lib/ioquake3/ioquake3 "$@"
EOF
cat > %{buildroot}%{_bindir}/ioq3demo <<'EOF'
#!/bin/sh
exec %{_prefix}/lib/ioquake3/ioquake3 +set sv_pure 0 +set vm_cgame 0 +set vm_game 0 +set vm_ui 0 +set fs_game demoq3 "$@"
EOF
chmod 755 %{buildroot}%{_bindir}/ioquake3 %{buildroot}%{_bindir}/ioq3demo

# devel tools
%ifarch %{arch_with_vm}
install -m 755 %{__builddir}/tools/*/q3{lcc,cpp,rcc,asm} %{buildroot}%{_bindir}
%endif

%post
echo 'copy pak[0-8].pk3 to /usr/lib/ioquake3/baseq3/'

%files
%license COPYING.txt
%doc README.md docs/id-readme.txt
%doc docs/voip-readme.txt docs/opengl2-readme.md
%{_bindir}/ioq*
%{_prefix}/lib/ioquake3
%{_datadir}/applications/*
%{_datadir}/icons/hicolor/scalable/apps/quake3.svg
%{_datadir}/metainfo/*
%{_datadir}/pixmaps/*

%files devel
%doc code/tools/lcc/COPYRIGHT
%ifarch %{arch_with_vm}
%{_bindir}/q3*
%endif

%changelog
