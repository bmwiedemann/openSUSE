#
# spec file for package ibus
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


%define flavor @BUILD_FLAVOR@%nil

%define with_gtk4 0
%define with_emoji 1

%if "%{flavor}" == "gtk4"
%define with_gtk4 1
%define nsuffix _%{flavor}
%endif

# gnome-desktop-testing is only available in Tumbleweed/Factory. Leap
# 16.0/16.1 build the main package without the tests subpackage.
%if ! 0%{?with_gtk4}
%if 0%{?suse_version} >= 1699
%define with_installed_tests 1
%endif
%endif

%if ! %{defined _distconfdir}
%define _distconfdir %{_sysconfdir}
%else
%define use_usretc 1
%endif

%define _name   ibus
Name:           %{_name}%{?nsuffix}
Version:        1.5.35
%global _version 1.5.35
Release:        0
Summary:        The "Intelligent Input Bus" input method
License:        LGPL-2.1-or-later
Group:          System/I18n/Chinese
URL:            https://github.com/ibus/
Source:         https://github.com/ibus/ibus/releases/download/%{_version}/%{_name}-%{_version}.tar.gz
Source2:        README.SUSE
Source3:        xim.ibus.suse.template
Source4:        xim.d-ibus-121
Source7:        macros.ibus
Source10:       ibus-autostart
Source11:       ibus-autostart.desktop
Source12:       20-defaults-openSUSE.conf
Source13:       20-ibus-plasma-setup.sh
Source20:       ibus-tests-run-test.sh
Source99:       baselibs.conf
# PATFH-FIX-OPENSUSE ibus-xim-fix-re-focus-after-lock.patch bnc#874869 tiwai@suse.de
# Fix lost XIM input after screenlock
Patch4:         ibus-xim-fix-re-focus-after-lock.patch
# PATCH-FIX-UPSTREAM ftake@geeko.jp
# Select an IM engine instead of xkb engine at the first login
Patch8:         im-engines-precede-xkb.patch
# PATCH-FIX-SLE hide-setup-menu.patch bnc#899259  qzhao@suse.com
# ibus-setup should not launch from main menu.
Patch10:        hide-setup-menu.patch
# PATCH-FIX-SLE setup-switch-im.patch bnc#899259  qzhao@suse.com
# switch to ibus when ibus not running.
Patch11:        setup-switch-im.patch
# PATCH-FIX-SLE ibus-disable-engines-preload-in-GNOME.patch bnc#1036729 qzhao@suse.com
# Disable ibus engines preload in GNOME for These works are handled by gnome-shell.
Patch12:        ibus-disable-engines-preload-in-GNOME.patch
BuildRequires:  vala >= 0.31.1
BuildRequires:  pkgconfig(dbusmenu-glib-0.4)
BuildRequires:  pkgconfig(dbusmenu-gtk3-0.4)
BuildRequires:  pkgconfig(glib-2.0) >= 2.84.0
BuildRequires:  pkgconfig(gtk+-3.0) >= 3.12.0
BuildRequires:  pkgconfig(iso-codes)
BuildRequires:  pkgconfig(libnotify)
BuildRequires:  pkgconfig(systemd) >= 0.7.5
BuildRequires:  pkgconfig(wayland-client) >= 1.2.0
BuildRequires:  pkgconfig(wayland-protocols)
%if ! 0%{?with_gtk4}
BuildRequires:  fdupes
BuildRequires:  gettext-devel
BuildRequires:  gobject-introspection-devel >= 0.9.6
BuildRequires:  gtk-doc >= 1.9
BuildRequires:  libtool
BuildRequires:  pkgconfig
BuildRequires:  python3-dbus-python-devel
BuildRequires:  python3-gobject-devel
BuildRequires:  setxkbmap
BuildRequires:  unicode-ucd
BuildRequires:  pkgconfig(dbus-glib-1)
BuildRequires:  pkgconfig(dconf) >= 0.7.5
BuildRequires:  pkgconfig(gtk+-2.0)
BuildRequires:  pkgconfig(libnotify) >= 0.7
BuildRequires:  pkgconfig(python3)
# copy_deep method is supported since 0.31.1
BuildRequires:  systemd-rpm-macros
BuildRequires:  x11-tools
BuildRequires:  xvfb-run
BuildRequires:  pkgconfig(json-glib-1.0)
BuildRequires:  pkgconfig(vapigen)
BuildRequires:  pkgconfig(xkbcommon)
%if %{with_emoji}
Requires:       %{_name}-dict-emoji = %{version}
%endif
Requires:       dconf
Requires:       iso-codes
Requires:       libibus-1_0-5 = %{version}
Requires:       python3-dbus-python
Requires:       python3-gobject
Requires:       python3-gobject-Gdk
# ibus-setup will require typelib(Gdk) typelib(GdkX11), typelib(Gtk)
# which are provided by two packages in openSUSE, so we limit their
# versions to 3.0 only.
Requires:       typelib-1_0-Gtk-3_0
Provides:       locale(ja;ko;zh)
%if %{with_emoji}
BuildRequires:  unicode-emoji
BuildRequires:  pkgconfig(cldr-emoji-annotation)
%endif
%endif

%description
IBus, short for Intelligent Input Bus, is an input framework. IBus
plugins then provide the particular logic how to translate keypresses
to input characters and possibly show disambiguation windows around
the text cursor.

%if 0%{?with_installed_tests}
%package tests
Summary:        Upstream testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       dbus-1-daemon
Requires:       glib2-tools
Requires:       glibc-locale
Requires:       gnome-desktop-testing
Requires:       grep
Requires:       ibus-gtk3 = %{version}-%{release}
Requires:       sed
Requires:       setxkbmap
Requires:       util-linux
Requires:       which
Requires:       xkeyboard-config
Requires:       xprop

%description tests
The upstream installed tests for IBus, built from the same tarball.
They exercise the installed daemon, library and data. Run them with
gnome-desktop-testing-runner ibus.
%endif

%if ! 0%{?with_gtk4}
%package -n libibus-1_0-5
Summary:        IBus libraries
Group:          System/Libraries

%description -n libibus-1_0-5
This package contains the libraries for IBus

%package -n typelib-1_0-IBus-1_0
Summary:        Introspection bindings for IBus
Group:          System/Libraries

%description -n typelib-1_0-IBus-1_0
This package contains the introspection bindings for the IBus library.

%if %{with_emoji}
%package dict-emoji
Summary:        Emoji dictionary for IBus
Group:          System/I18n/Chinese
BuildArch:      noarch
# make sure old ibus package containing emoji dict files is updated
Conflicts:      ibus < 1.5.22

%description dict-emoji
This package contains data of emoji dictionary for IBus and other applications
%endif

%package gtk
Summary:        IBus input method support for gtk2 applications
Group:          System/I18n/Chinese
Requires:       %{_name} = %{version}
Supplements:    (ibus and gtk2)
%{gtk2_immodule_requires}

%description gtk
This package contains ibus im module for use by gtk2.

%package gtk3
Summary:        IBus input method support for gtk3 applications
Group:          System/I18n/Chinese
Requires:       %{_name} = %{version}
Supplements:    (ibus and gtk3)
%{gtk3_immodule_requires}

%description gtk3
This package contains ibus im module for use by gtk3.

%package devel
Summary:        Development tools for ibus
Group:          Development/Libraries/Other
Requires:       dbus-1-devel
Requires:       glib2-devel
Requires:       gtk-doc
Requires:       ibus = %{version}
Requires:       libibus-1_0-5 = %{version}
Requires:       typelib-1_0-IBus-1_0 = %{version}

%description devel
The ibus-devel package contains the header files and developer
docs for ibus.

%lang_package

%else

%package -n %{_name}-gtk4
Summary:        IBus input method support for gtk4 applications
# on 15.4, both gtk4-devel and gtk4-devel-32bit provide pkgconfig(gtk4)
Group:          System/I18n/Chinese
BuildRequires:  gtk4-devel
BuildRequires:  pkgconfig(dbus-1)
Requires:       %{_name} = %{version}
Supplements:    (ibus and gtk4)
%{gtk4_immodule_requires}

%description -n %{_name}-gtk4
This package contains ibus im module for use by gtk4.
%endif

%prep
%setup -q -n %{_name}-%{_version}
# drop the main.c file - ensure it's regenerated from vala
rm -f tools/ibus_vala.stamp
%patch -P 4 -p1
%patch -P 8 -p1

cp -r %{SOURCE2} .
cp -r %{SOURCE3} .
cp -r %{SOURCE4} .
sed -i 1i"SYS_LIB=%{_lib}" xim.d-ibus-121
cp -r %{SOURCE10} .
cp -r %{SOURCE11} .

%patch -P 10 -p1
%patch -P 11 -p1
%patch -P 12 -p1

%build
%configure --disable-static \
           --libexecdir=%{_libexecdir}/ibus \
           --enable-wayland \
%if %{with_emoji}
           --enable-emoji-dict \
%else
           --disable-emoji-dict \
%endif
           --disable-python2 \
%if ! 0%{?with_gtk4}
           --enable-gtk3 \
           --disable-gtk4 \
%if 0%{?with_installed_tests}
           --enable-install-tests \
%endif
           --enable-vala \
           --enable-appindicator \
           --with-python=python3 \
           --enable-python-library \
           --enable-introspection \
           --enable-gtk-doc \
           --enable-surrounding-text \
%else
           --disable-dconf \
           --disable-emoji-dict \
           --disable-unicode-dict \
           --disable-xim \
           --disable-gtk2 \
           --disable-gtk3 \
           --disable-tests \
           --enable-gtk4
# test code fails to build without xim
%endif

# non-parallel to have reproducible results in spite of non-deterministic build scripts https://github.com/ibus/ibus/issues/2272
make

%if ! 0%{?with_gtk4}
%check
# ibus-compose needs a display and a window manager (upstream 'wm'
# test dependency), skipped like in the Fedora build.
# ibus-share needs a valid machine-id, which the build VM does not have.
skip="ibus-compose ibus-share"
%ifarch %{ix86}
# test-deserialize.py segfaults on i586 in GLib.Variant.__del__ after a
# g_atomic_ref_count_dec assertion. It passes on x86_64.
skip="$skip test-deserialize.py"
%endif
xvfb-run -a make check DISABLE_GUI_TESTS="$skip"
%endif

%install
%make_install

# Remove libtool archives
find %{buildroot} -type f -name "*.la" -delete -print

%if 0%{?with_installed_tests}
# The ibus-desktop-testing session wrapper needs a full GNOME/gdm
# session, so it is not shipped. The installed tests stay.
rm -f %{buildroot}%{_bindir}/ibus-desktop-testing-runner
rm -f %{buildroot}%{_libexecdir}/ibus/ibus-desktop-testing-autostart
rm -f %{buildroot}%{_libexecdir}/ibus/ibus-desktop-testing-module
rm -rf %{buildroot}%{_datadir}/ibus/tests
insttests=%{buildroot}%{_libexecdir}/ibus/installed-tests/ibus
metadir=%{buildroot}%{_datadir}/installed-tests/ibus
test -d "$insttests" || { echo "installed tests missing: $insttests" >&2; exit 1; }
expected_tests="ibus-bus ibus-compose-locales ibus-config \
    ibus-configservice ibus-engine-switch ibus-factory \
    ibus-inputcontext ibus-inputcontext-create ibus-keynames \
    ibus-registry ibus-serializable ibus-share ibus-util \
    xkb-latin-layouts"
for name in $expected_tests; do
    test -f "$metadir/$name.test" || { echo "expected test metadata missing: $name.test" >&2; exit 1; }
    test -x "$insttests/$name" || { echo "expected test program missing: $name" >&2; exit 1; }
done
install -Dpm 0755 %{SOURCE20} "$insttests/run-test"
for meta in "$metadir"/*.test; do
    test -f "$meta" || { echo "no .test metadata in $metadir" >&2; exit 1; }
    name=$(basename "$meta" .test)
    grep -q '^Exec=' "$meta" || { echo "Exec= not in $meta" >&2; exit 1; }
    sed -i "s|^Exec=.*|Exec=%{_libexecdir}/ibus/installed-tests/ibus/run-test $name %{_datadir}/installed-tests/ibus --tap|" "$meta"
done
%endif

%if ! 0%{?with_gtk4}
# autostart
mkdir -p %{buildroot}%{_distconfdir}/X11/xim.d/
install -m 644 xim.d-ibus-121 %{buildroot}%{_distconfdir}/X11/xim.d/ibus
mkdir -p %{buildroot}%{_bindir}
install -c -m 0755 ibus-autostart %{buildroot}%{_bindir}/ibus-autostart
mkdir -p %{buildroot}%{_sysconfdir}/xdg/autostart
install -c -m 0644 ibus-autostart.desktop %{buildroot}%{_sysconfdir}/xdg/autostart/ibus-autostart.desktop

# systemd conf
mkdir -p %{buildroot}%{_userunitdir}/org.freedesktop.IBus.session.generic.service.d
install -c -m 0644 %{SOURCE12} %{buildroot}%{_userunitdir}/org.freedesktop.IBus.session.generic.service.d

# setup script for Plasma
install -D -m 0755 %{SOURCE13} %{buildroot}%{_distconfdir}/xdg/plasma-workspace/env/20-ibus-plasma-setup.sh

PRIORITY=40
pushd %{buildroot}%{_distconfdir}/X11/xim.d/
    for lang in am ar as bn el fa gu he hi hr ja ka kk kn ko lo ml my \
                pa ru sk vi zh_TW zh_CN zh_HK zh_SG \
                de fr it es nl cs pl da nn nb fi en sv
    do
        mkdir $lang
        pushd $lang
            ln -s ../ibus $PRIORITY-ibus
        popd
    done
popd

mkdir -p %{buildroot}%{_datadir}/pixmaps
ln -sf %{_datadir}/icons/hicolor/48x48/apps/ibus-keyboard.png \
  %{buildroot}%{_datadir}/pixmaps/ibus-keyboard.png

# touch for %%ghost
touch %{buildroot}/%{_sysconfdir}/dconf/db/ibus

# install macros
mkdir -p %{buildroot}%{_rpmmacrodir}
install -m 644 %{SOURCE7} %{buildroot}%{_rpmmacrodir}

%fdupes %{buildroot}

%find_lang ibus10 %{?no_lang_C}

%pre
%systemd_user_pre org.freedesktop.IBus.session.GNOME.service org.freedesktop.IBus.session.generic.service

%post
%glib2_gsettings_schema_post
%systemd_user_post org.freedesktop.IBus.session.GNOME.service org.freedesktop.IBus.session.generic.service

%posttrans
dconf update

%preun
%systemd_user_preun org.freedesktop.IBus.session.GNOME.service org.freedesktop.IBus.session.generic.service

%postun
%glib2_gsettings_schema_postun
dconf update
%systemd_user_postun org.freedesktop.IBus.session.GNOME.service org.freedesktop.IBus.session.generic.service

%post gtk
%{gtk2_immodule_post}

%postun gtk
%{gtk2_immodule_postun}

%post -n libibus-1_0-5 -p /sbin/ldconfig
%postun -n libibus-1_0-5 -p /sbin/ldconfig

%post gtk3
%{gtk3_immodule_post}

%postun gtk3
%{gtk3_immodule_postun}

%else

# cleanup stuff that is packaged as part of the main ibus flavor
rm -rf %{buildroot}%{_datadir}
rm -rf %{buildroot}%{_includedir}
rm -rf %{buildroot}%{_bindir}
rm -rf %{buildroot}%{_libexecdir}/ibus
rm -rf %{buildroot}%{_libdir}/libibus*
rm -rf %{buildroot}%{_libdir}/pkgconfig
rm -rf %{buildroot}%{_prefix}/lib/systemd
rm -rf %{buildroot}%{_sysconfdir}/xdg
rm -rf %{buildroot}%{_distconfdir}/xdg

%post -n %{_name}-gtk4
%{gtk4_immodule_post}

%postun -n %{_name}-gtk4
#{gtk4_immodule_postun} there is a syntax error in the macro from gtk4-devel
if [ $1 -eq 0 ]; then
  if [[ -x %{_bindir}/gio-querymodules-64 ]]; then
    %{_bindir}/gio-querymodules-64 %{_libdir}/gtk-4.0/4.0.0/immodules
  else
    %{_bindir}/gio-querymodules %{_libdir}/gtk-4.0/4.0.0/immodules
  fi
fi
%endif

%if ! 0%{?with_gtk4}
%files
%doc AUTHORS README README.SUSE xim.ibus.suse.template
%license COPYING
%{_rpmmacrodir}/macros.ibus
%if %{defined use_usretc}
%dir %{_distconfdir}/X11
%dir %{_distconfdir}/X11/xim.d
%{_distconfdir}/X11/xim.d/*
%else
%config %{_sysconfdir}/X11/xim.d/*
%endif
%dir %{_sysconfdir}/xdg/Xwayland-session.d
%{_sysconfdir}/xdg/Xwayland-session.d/10-ibus-x11
%{_bindir}/ibus
%{_bindir}/ibus-autostart
%{_bindir}/ibus-daemon
%{_bindir}/ibus-setup
%dir %{_datadir}/ibus
%{_datadir}/ibus/component
%dir %{_datadir}/ibus/dicts
%{_datadir}/ibus/dicts/unicode-*.dict
%{_datadir}/ibus/engine
%{_datadir}/ibus/keymaps
%{_datadir}/ibus/setup
%{_datadir}/applications/org.freedesktop.IBus.Setup.desktop
%{_datadir}/applications/org.freedesktop.IBus.Panel.Wayland.Gtk3.desktop
%dir %{_datadir}/GConf
%dir %{_datadir}/GConf/gsettings
%{_datadir}/GConf/gsettings/ibus.convert
%{_datadir}/glib-2.0/schemas/org.freedesktop.ibus.gschema.xml
%{_datadir}/icons/hicolor/*/apps/ibus*.*
%{_datadir}/pixmaps/ibus-keyboard.png
%{_libexecdir}/ibus
%if 0%{?with_installed_tests}
%exclude %{_libexecdir}/ibus/installed-tests
%endif
%{_datadir}/bash-completion/completions/ibus.bash
%{_datadir}/dbus-1/services/*.service
# This file is generated by dconf update
%ghost %{_sysconfdir}/dconf/db/ibus
%dir %{_sysconfdir}/dconf/db/ibus.d
# This file is not a config file. Users may not modify it.
%config %{_sysconfdir}/dconf/db/ibus.d/00-upstream-settings
%config %{_sysconfdir}/dconf/profile/ibus
%config %{_sysconfdir}/xdg/autostart/ibus-autostart.desktop
%dir %{_distconfdir}/xdg/plasma-workspace
%dir %{_distconfdir}/xdg/plasma-workspace/env
%{_distconfdir}/xdg/plasma-workspace/env/20-ibus-plasma-setup.sh
%{_mandir}/man1/ibus.1%{ext_man}
%{_mandir}/man1/ibus-daemon.1%{ext_man}
%{_mandir}/man1/ibus-setup.1%{ext_man}
%{_mandir}/man5/00-upstream-settings.5%{ext_man}
%{_mandir}/man5/ibus.5%{ext_man}
%dir %{_userunitdir}/gnome-session.target.wants
%{_userunitdir}/gnome-session.target.wants/org.freedesktop.IBus.session.GNOME.service
%{_userunitdir}/*.service
%{_userunitdir}/org.freedesktop.IBus.session.generic.service.d

%if %{with_emoji}
%{_datadir}/applications/org.freedesktop.IBus.Panel.Emojier.desktop
%{_datadir}/applications/org.freedesktop.IBus.Panel.Extension.Gtk3.desktop
%{_mandir}/man7/ibus-emoji.7%{ext_man}
%endif
%{python3_sitearch}/gi/overrides/IBus.py
%{python3_sitearch}/gi/overrides/__pycache__/IBus.cpython-*.pyc

%if 0%{?with_installed_tests}
%files tests
%dir %{_libexecdir}/ibus/installed-tests
%dir %{_libexecdir}/ibus/installed-tests/ibus
%{_libexecdir}/ibus/installed-tests/ibus/*
%dir %{_datadir}/installed-tests
%dir %{_datadir}/installed-tests/ibus
%{_datadir}/installed-tests/ibus/*
%endif

%files lang -f ibus10.lang

%files -n libibus-1_0-5
%{_libdir}/libibus-1.0.so.*

%if %{with_emoji}
%files dict-emoji

%dir %{_datadir}/ibus/dicts
%{_datadir}/ibus/dicts/emoji-*.dict
%endif

%files -n typelib-1_0-IBus-1_0
%{_libdir}/girepository-1.0/IBus-1.0.typelib

%files gtk
%{_libdir}/gtk-2.0/*/immodules/im-ibus.so

%files gtk3
%{_libdir}/gtk-3.0/3.0.0/immodules/im-ibus.so

%files devel
%{_libdir}/libibus-1.0.so
%{_includedir}/ibus-1.0
%{_datadir}/gtk-doc/html/ibus
%{_libdir}/pkgconfig/ibus-1.0.pc
%{_datadir}/gettext/its/ibus.*
%{_datadir}/gir-1.0/IBus-1.0.gir
%{_datadir}/vala/vapi/ibus-1.0.deps
%{_datadir}/vala/vapi/ibus-1.0.vapi

%else

%files -n %{_name}-gtk4
%dir %{_libdir}/gtk-4.0/4.0.0/immodules
%{_libdir}/gtk-4.0/4.0.0/immodules/libim-ibus.so
%endif

%changelog
