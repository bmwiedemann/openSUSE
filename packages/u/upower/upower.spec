#
# spec file for package upower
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


%bcond_with libimobile
%if %{with libimobile}
%define idevice enabled
%if 0%{?suse_version} > 1500 || 0%{?sle_version} >= 150400
%define libplist2 1
%else
%define libplist2 0
%endif
%else
%define idevice disabled
%endif
Name:           upower
Version:        1.91.5
Release:        0
Summary:        Power Device Enumeration Framework
License:        GPL-2.0-or-later
URL:            https://upower.freedesktop.org/
#Source:         https://gitlab.freedesktop.org/upower/upower/-/archive/v%%{version}/upower-v%%{version}.tar.bz2
Source:         %{name}-%{version}.tar.zst
Source1:        upower.rpmlintrc
# PATCH-FIX-OPENSUSE: Skip installation of test-only dependencies
Patch1:         skip-tests-install.patch
# PATCH-FIX-OPENSUSE: No need on SUSE to grant root user addtional polkit rights, bsc#1265867
# This is a revert of mainline commit d75f2dbee4df2bc20df840
Patch3:         policy-org.freedesktop.upower.rules-grant-permission-for-skipping-the-inhibitor.patch
BuildRequires:  intltool
BuildRequires:  libtool
BuildRequires:  meson >= 0.60.0
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(dbus-glib-1)
BuildRequires:  pkgconfig(gio-2.0) >= 2.76.0
BuildRequires:  pkgconfig(gio-unix-2.0) >= 2.76.0
BuildRequires:  pkgconfig(glib-2.0) >= 2.76.0
BuildRequires:  pkgconfig(gobject-2.0) >= 2.76.0
BuildRequires:  pkgconfig(gobject-introspection-1.0) >= 0.9.9
BuildRequires:  pkgconfig(gtk-doc) >= 1.11
BuildRequires:  pkgconfig(gudev-1.0) >= 235
BuildRequires:  pkgconfig(libusb-1.0) >= 1.0.0
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(udev)
%{?systemd_requires}
%if %{with libimobile}
BuildRequires:  pkgconfig(libimobiledevice-1.0) >= 0.9.7
%if %{libplist2}
BuildRequires:  pkgconfig(libplist-2.0)
%else
BuildRequires:  pkgconfig(libplist) >= 0.12
%endif
%endif

%description
UPower is an abstraction for enumerating power devices, listening to
device events and querying history and statistics. Any application or
service on the system can access the org.freedesktop.UPower service
via the system message bus. Some operations (such as suspending the
system) are restricted using PolicyKit.

%package -n libupower-glib3
Summary:        Power Device Enumeration Framework - Library
Recommends:     %{name}

%description -n libupower-glib3
UPower is an abstraction for enumerating power devices, listening to
device events and querying history and statistics. Any application or
service on the system can access the org.freedesktop.UPower service
via the system message bus. Some operations (such as suspending the
system) are restricted using PolicyKit.

%package -n typelib-1_0-UpowerGlib-1_0
Summary:        Power Device Enumeration Framework - Introspection bindings

%description -n typelib-1_0-UpowerGlib-1_0
UPower is an abstraction for enumerating power devices, listening to
device events and querying history and statistics. Any application or
service on the system can access the org.freedesktop.UPower service
via the system message bus. Some operations (such as suspending the
system) are restricted using PolicyKit.

This package provides the GObject Introspection bindings for
libupower-glib.

%package -n libupower-glib-devel
Summary:        Power Device Enumeration Framework - Development Files
Requires:       libupower-glib3 = %{version}
Requires:       typelib-1_0-UpowerGlib-1_0 = %{version}
Provides:       %{name}-devel = %{version}

%description -n libupower-glib-devel
UPower is an abstraction for enumerating power devices, listening to
device events and querying history and statistics. Any application or
service on the system can access the org.freedesktop.UPower service
via the system message bus. Some operations (such as suspending the
system) are restricted using PolicyKit.

%package tests
Summary:        Upstream testsuite for UPower
License:        GPL-2.0-or-later AND LGPL-2.1-or-later
# The integration test launches the installed daemon and CLI
Requires:       %{name} = %{version}-%{release}
Requires:       gnome-desktop-testing
Requires:       python3-dbus-python
Requires:       python3-dbusmock
Requires:       python3-gobject
Requires:       python3-packaging
Requires:       typelib-1_0-UpowerGlib-1_0 = %{version}
Requires:       umockdev
Requires:       (libumockdev-preload.so.0()(64bit) or libumockdev-preload.so.0)
Requires:       typelib(UMockdev)
BuildArch:      noarch

%description tests
The upstream integration testsuite for UPower. It exercises the
installed upowerd daemon and the upower command line tool through a
private D-Bus instance and a simulated sysfs, using umockdev.

Run the tests with:
  gnome-desktop-testing-runner -t 1800 upower

%lang_package

%prep
%autosetup -p1

%build
%meson \
	--libexecdir=%{_libexecdir}/upower \
	-Didevice=%{idevice} \
	%{nil}
%meson_build

%install
%meson_install
%find_lang %{name}

# Install the upstream integration test for the tests subpackage
testlibexec=%{buildroot}%{_libexecdir}/upower
install -d "$testlibexec/tests"
install -m 0755 src/linux/integration-test.py "$testlibexec/"
install -m 0755 src/linux/output_checker.py "$testlibexec/"
grep -q '^#! *%{_bindir}/env python3' "$testlibexec/output_checker.py" || { echo 'output_checker.py lost its env shebang' >&2; exit 1; }
sed -i '1s|^#! *%{_bindir}/env python3.*|#!%{_bindir}/python3|' "$testlibexec/output_checker.py"
install -m 0644 src/linux/tests/*.device "$testlibexec/tests/"
install -d %{buildroot}%{_datadir}/installed-tests/upower
grep -q '@libexecdir@' src/upower-integration.test.in || { echo 'upower-integration.test.in lost the @libexecdir@ placeholder' >&2; exit 1; }
sed 's|@libexecdir@|%{_libexecdir}|g' src/upower-integration.test.in > %{buildroot}%{_datadir}/installed-tests/upower/upower-integration.test

%check
%meson_test

%pre
%service_add_pre upower.service

%post
%{?udev_rules_update:%udev_rules_update}
%service_add_post upower.service
%{udev_hwdb_update}

%preun
%service_del_preun upower.service

%postun
%service_del_postun upower.service
%{udev_hwdb_update}

%ldconfig_scriptlets -n libupower-glib3

%files
%license COPYING
%doc NEWS AUTHORS HACKING.md README.md
%dir %{_sysconfdir}/UPower
%config(noreplace) %{_sysconfdir}/UPower/UPower.conf
%dir %{_sysconfdir}/UPower/UPower.conf.d
%{_sysconfdir}/UPower/UPower.conf.d/README.md
%{_bindir}/upower
%dir %{_libexecdir}/upower
%{_libexecdir}/upower/upowerd
%{_udevrulesdir}/*.rules
%{_udevhwdbdir}/*.hwdb
%{_unitdir}/upower.service
%{_datadir}/dbus-1/system.d/org.freedesktop.UPower.conf
%{_datadir}/dbus-1/interfaces/org.freedesktop.UPower.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.UPower.Device.xml
%{_datadir}/dbus-1/interfaces/org.freedesktop.UPower.KbdBacklight.xml
%{_datadir}/dbus-1/system-services/org.freedesktop.UPower.service
%{_mandir}/man1/upower.1%{?ext_man}
%{_mandir}/man7/UPower.7%{?ext_man}
%{_mandir}/man8/upowerd.8%{?ext_man}
%{_datadir}/polkit-1/actions/org.freedesktop.upower.policy
# Removed by reverting: d75f2dbee4df2
# %%{_datadir}/polkit-1/rules.d/org.freedesktop.upower.rules
%{_datadir}/zsh/site-functions/_upower

# This is created via systemd upower.service nowadays
# ReadWritePaths=/var/lib/upower
# StateDirectory=upower
%ghost %dir %attr(0755, root, root) %{_localstatedir}/lib/upower

%files tests
%license COPYING
%{_libexecdir}/upower/integration-test.py
%{_libexecdir}/upower/output_checker.py
%{_libexecdir}/upower/tests/
%dir %{_datadir}/installed-tests
%dir %{_datadir}/installed-tests/upower
%{_datadir}/installed-tests/upower/upower-integration.test

%files -n libupower-glib3
%{_libdir}/libupower-glib.so.*

%files -n typelib-1_0-UpowerGlib-1_0
%{_libdir}/girepository-1.0/UPowerGlib-1.0.typelib

%files -n libupower-glib-devel
%doc %{_datadir}/gtk-doc/
%{_includedir}/libupower-glib/
%{_libdir}/pkgconfig/upower-glib.pc
%{_libdir}/libupower-glib.so
%{_datadir}/gir-1.0/UPowerGlib-1.0.gir

%files lang -f %{name}.lang

%changelog
