#
# spec file for package gimp-plugin-resynthesizer
#
# Copyright (c) 2025 SUSE LLC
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


Name:           gimp-plugin-resynthesizer
Version:        3.0.1+git21.a05427e
Release:        0
License:        GPL-3.0-or-later
Summary:        Suite of gimp plugins for texture synthesis
URL:            https://github.com/bootchk/resynthesizer
Group:          Productivity/Graphics/Bitmap Editors
Source0:         resynthesizer-%{version}.tar.xz
Source1:        gimp-plugin-resynthesizer-rpmlintrc
Source2:        gimp-plugin-resynthesizer-tests-run
# Test-only, not submitted upstream: fall back to the passed image when
# GIMP 3.2 leaves no untitled result image.
Patch0:         gimp32-result-image.patch
BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  gimp-devel >= 3.0
BuildRequires:  meson
BuildRequires:  ninja
BuildRequires:  fdupes
BuildRequires:  pkgconfig(glib-2.0)

%description
This package is a set of plugins for use with the Gimp program.
The package includes:

- resynthesizer plugin engine (without a GUI)
- resynthesizer-gui plugin control panel for the engine
- various plugins (in Python language) that call the resynthesizer engine

%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       gimp
Requires:       grep
Requires:       python3-gobject
Requires:       xvfb-run

%description tests
The upstream test suite for the resynthesizer GIMP plugins. It runs the
testResynth plugin inside GIMP and compares the generated images with
the reference images.

Run the tests with:
%{_libexecdir}/gimp-plugin-resynthesizer-tests/run

%prep
%autosetup -p1 -n resynthesizer-%{version}

# fix shebangs
find . -name \*.scm -print0 | xargs -0 -l sed -i -e 's^#!%{_bindir}/env gimp^#!%{_bindir}/gimp^'
sed -i -e 's^#!%{_bindir}/env python^#!%{_bindir}/python^' test/testResynth.py

%build
%meson -Dinstall-test=true
%meson_build

%install
%meson_install
rm -f %{buildroot}%{_datadir}/locale/*/LC_MESSAGES/resynthesizer3.mo

# test data and runner for the -tests subpackage
install -d %{buildroot}%{_datadir}/gimp-plugin-resynthesizer-tests
cp -a test/in_images test/reference_out_images_3 %{buildroot}%{_datadir}/gimp-plugin-resynthesizer-tests/
install -d %{buildroot}%{_libexecdir}/gimp-plugin-resynthesizer-tests
install -m 0755 %{SOURCE2} %{buildroot}%{_libexecdir}/gimp-plugin-resynthesizer-tests/run

# point the installed test plugin at the installed data and a writable dir
t=%{buildroot}%{_libdir}/gimp/3.0/plug-ins/testResynth/testResynth.py
grep -q '^testdir = "/work/resynthesizer/test/"' "$t" || { echo "testdir line not found in $t" >&2; exit 1; }
sed -i 's|^testdir = .*|testdir = "%{_datadir}/gimp-plugin-resynthesizer-tests/"|' "$t"
grep -q '^tmpDirName = "/work/" + tmpName' "$t" || { echo "tmpDirName line not found in $t" >&2; exit 1; }
sed -i 's|^tmpDirName = "/work/" + tmpName|tmpDirName = os.environ.get("RESYNTH_TEST_TMPDIR", "%{_localstatedir}/tmp") + "/" + tmpName|' "$t"

%fdupes %{buildroot}

%check
%meson_test ../test

%files
%doc README.md
%license COPYING
%exclude %{_libdir}/gimp/3.0/plug-ins/testResynth
%{_libdir}/gimp/3.0/plug-ins/*

%files tests
%license COPYING
%{_libexecdir}/gimp-plugin-resynthesizer-tests/
%{_libdir}/gimp/3.0/plug-ins/testResynth/
%{_datadir}/gimp-plugin-resynthesizer-tests/

%changelog
