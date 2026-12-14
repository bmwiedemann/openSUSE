#
# spec file for package ibus-hangul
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


Name:           ibus-hangul
Version:        1.5.5
Release:        0
Summary:        The Hangul engine for IBus input platform
License:        GPL-2.0-or-later
Group:          System/I18n/Korean
URL:            https://github.com/libhangul/ibus-hangul
Source:         https://github.com/libhangul/ibus-hangul/archive/%{version}/%{name}-%{version}.tar.gz
Source1:        ibus-hangul-gui-test.sh
BuildRequires:  fdupes
BuildRequires:  gettext
BuildRequires:  hicolor-icon-theme
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  pkgconfig(ibus-1.0)
BuildRequires:  pkgconfig(libhangul)
BuildRequires:  pkgconfig(python3)
Requires:       ibus
Requires:       python3-gobject
# Make sure there is a font available. Pango 1.44 requires
# a scalable font. However, since scalable-font-ko does not
# pull the current default Korean font, Noto Sans KR, thereby
# this spec files specifies its concrete font package name.
Requires:       scalable-font-ko
Recommends:     noto-sans-kr-fonts
Provides:       locale(ibus:ko)

%description
The Hangul engine for IBus platform. It provides Korean input method from
libhangul.

# gnome-desktop-testing is only available in Tumbleweed/Factory. Leap
# 16.0/16.1 build the main package without the tests subpackage.
%if 0%{?suse_version} >= 1699
%define with_installed_tests 1

%package tests
Summary:        Upstream testsuite for %{name}
Group:          System/I18n/Korean
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       dbus-1-daemon
Requires:       gnome-desktop-testing
Requires:       ibus
Requires:       ibus-gtk3

%description tests
The upstream GUI test for the IBus Hangul engine, installed so it can be
run against the installed package. Run it with
gnome-desktop-testing-runner ibus-hangul.
%endif

%prep
%setup -q

%build
autoreconf -fi
%configure --disable-static \
%if 0%{?with_installed_tests}
           --enable-installed-tests \
%endif
           --libexecdir=%{_ibus_libexecdir}
%make_build

%install
%make_install
ln -sf %{_ibus_libexecdir}/ibus-setup-hangul %{buildroot}%{_bindir}/ibus-setup-hangul
%if 0%{?with_installed_tests}
test_bin=%{buildroot}%{_ibus_libexecdir}/installed-tests/%{name}/%{name}
test_meta=%{buildroot}%{_datadir}/installed-tests/%{name}/%{name}.test
test -x "$test_bin" || { echo "installed test program $test_bin is missing" >&2; exit 1; }
grep -q '^Exec=' "$test_meta" || { echo "Exec= not found in $test_meta" >&2; exit 1; }
install -Dpm 0755 %{SOURCE1} %{buildroot}%{_ibus_libexecdir}/installed-tests/%{name}/run-test
sed -i 's|^Exec=.*|Exec=%{_ibus_libexecdir}/installed-tests/%{name}/run-test --tap|' "$test_meta"
%endif

%find_lang %{name}
%fdupes %{buildroot}

%check
# The GUI test in tests/ needs a live X display and an ibus session.
# Skip it with the upstream DISABLE_GUI_TESTS switch.
%make_build check DISABLE_GUI_TESTS="ibus-hangul"

%files -f %{name}.lang
# /usr/share/licenses is not owned by any package on SLE 12 SP2 and older
%license COPYING
%doc AUTHORS README
%{_bindir}/ibus-setup-hangul
%{_ibus_libexecdir}/ibus-engine-hangul
%{_ibus_libexecdir}/ibus-setup-hangul
%{_ibus_componentdir}/hangul.xml
%{_datadir}/applications/ibus-setup-hangul.desktop
%{_datadir}/icons/hicolor/64x64/apps/ibus-*.png
%{_datadir}/icons/hicolor/scalable/apps/ibus-*.svg
%{_datadir}/%{name}
%{_datadir}/glib-2.0/schemas/org.freedesktop.ibus.engine.hangul.gschema.xml
%{_datadir}/metainfo/org.freedesktop.ibus.engine.hangul.metainfo.xml

%if 0%{?with_installed_tests}
%files tests
%dir %{_ibus_libexecdir}/installed-tests
%dir %{_ibus_libexecdir}/installed-tests/%{name}
%{_ibus_libexecdir}/installed-tests/%{name}/%{name}
%{_ibus_libexecdir}/installed-tests/%{name}/run-test
%dir %{_datadir}/installed-tests
%dir %{_datadir}/installed-tests/%{name}
%{_datadir}/installed-tests/%{name}/%{name}.test
%endif

%changelog
