#
# spec file for package luanti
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


%define luantiuser %{name}
%define luantigroup %{name}
%bcond_without leveldb
%bcond_without redis
%bcond_without postgresql
Name:           luanti
Version:        5.18.1
Release:        0
Summary:        A InfiniMiner/Minecraft inspired game
License:        CC-BY-SA-3.0 AND LGPL-2.1-or-later
Group:          Amusements/Games/3D/Simulation
URL:            https://www.luanti.org/
Source:         https://github.com/luanti-org/%{name}/archive/%{version}/%{name}-%{version}.tar.gz
Source1:        luanti-rpmlintrc
Source2:        luanti@.service
Source3:        luanti-tests-run.sh
BuildRequires:  cmake
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  gcc-c++
BuildRequires:  gettext-tools
BuildRequires:  gmp-devel
BuildRequires:  google-arimo-fonts
BuildRequires:  google-cousine-fonts
BuildRequires:  google-droid-fonts
BuildRequires:  hicolor-icon-theme
BuildRequires:  irrlicht-devel
BuildRequires:  libXxf86vm-devel
BuildRequires:  libjpeg-devel
BuildRequires:  libzstd-devel
BuildRequires:  ncurses-devel
# Needed for symlink checking
BuildRequires:  opengl-games-utils
BuildRequires:  desktop-file-utils >= 0.25
BuildRequires:  pkgconfig
BuildRequires:  spatialindex-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  update-desktop-files
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(gl)
BuildRequires:  pkgconfig(jsoncpp)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libpng)
BuildRequires:  pkgconfig(libzip)
BuildRequires:  pkgconfig(luajit)
BuildRequires:  pkgconfig(openal)
BuildRequires:  pkgconfig(sdl2)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(vorbis)
BuildRequires:  pkgconfig(x11)
BuildRequires:  pkgconfig(xi)
BuildRequires:  pkgconfig(zlib)
%if %{with leveldb}
BuildRequires:  leveldb-devel
%endif
%if %{with redis}
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(hiredis)
%endif
%if %{with postgresql}
BuildRequires:  postgresql-devel
# Workaround for CMake's FindPostgreSQL.cmake depending on internal
# server headers even if just building a client application.
BuildRequires:  postgresql-server-devel
%endif
Requires:       %{name}-data = %{version}
Requires:       opengl-games-utils
Recommends:     %{name}-lang
Provides:       %{name}-runtime = %{version}
Obsoletes:      minetest < %{version}
Provides:       minetest = %{version}
Provides:       minetest-runtime = %{version}
Obsoletes:      minetest-lang < %{version}

%description
An infinite-world block sandbox game and a game engine, inspired by
InfiniMiner, Minecraft and the like.

%lang_package

%package -n %{name}server
Summary:        Luanti server
License:        LGPL-2.1-or-later
Group:          Amusements/Games/3D/Simulation
Requires:       %{name}-data = %{version}
Requires(pre):  shadow
Provides:       %{name}-runtime = %{version}
Provides:       group(%{luantigroup})
Provides:       user(%{luantiuser})
Obsoletes:      minetestserver < %{version}
Provides:       minetest-runtime = %{version}
Provides:       minetestserver = %{version}
%{?systemd_requires}

%description -n %{name}server
An infinite-world block sandbox game and a game engine, inspired by
InfiniMiner, Minecraft and the like.

This package contains a luanti server.

%package data
Summary:        Luanti shared data
License:        CC-BY-SA-3.0 AND LGPL-2.1-or-later
Group:          Amusements/Games/3D/Simulation
Requires:       google-arimo-fonts
Requires:       google-cousine-fonts
Requires:       google-droid-fonts
Obsoletes:      minetest-data < %{version}
Provides:       minetest-data = %{version}
BuildArch:      noarch

%description data
An infinite-world block sandbox game and a game engine, inspired by
InfiniMiner, Minecraft and the like.

This package contains data for luanti and luantiserver.

%package tests
Summary:        Upstream testsuite for Luanti
License:        CC-BY-SA-3.0 AND LGPL-2.1-or-later
Requires:       %{name} = %{version}-%{release}
Requires:       coreutils
Requires:       grep
Requires:       procps
Requires:       sed
BuildArch:      noarch

%description tests
The upstream functional testsuite for Luanti. It runs a headless devtest
server and client and executes the Lua integration tests against the
installed engine.

Run %{_libexecdir}/%{name}-tests/run to execute the testsuite.

%prep
%setup -q

# Purge bundled jsoncpp, lua and gmp libraries.
rm -rf lib/jsoncpp lib/lua lib/gmp

%build
%cmake \
%ifarch aarch64
%if 0%{suse_version} > 1550
  -DCMAKE_CXX_FLAGS="%{optflags} -mbranch-protection=none" \
%endif
%endif
  -DCUSTOM_DOCDIR="%{_docdir}/%{name}" \
  -DCUSTOM_LOCALEDIR="%{_datadir}/locale" \
  -DCUSTOM_SHAREDIR="%{_datadir}/%{name}" \
  -DBUILD_SERVER=ON \
  -DRUN_IN_PLACE=OFF \
  -DENABLE_GETTEXT=ON \
  -DENABLE_FREETYPE=ON \
  -DENABLE_SYSTEM_JSONCPP=ON \
  -DPNG_PNG_INCLUDE_DIR=$(pkg-config libpng --variable=includedir) \
  -DENABLE_SPATIAL=ON \
%if %{with leveldb}
  -DENABLE_LEVELDB=ON \
%else
  -DENABLE_LEVELDB=OFF \
%endif
%if %{with redis}
  -DENABLE_REDIS=ON \
%else
  -DENABLE_REDIS=OFF \
%endif
%if %{with postgresql}
  -DENABLE_POSTGRESQL=ON
%else
  -DENABLE_POSTGRESQL=OFF
%endif
%make_build

%install
%cmake_install

# Install the wrapper.
ln -s opengl-game-wrapper.sh %{buildroot}%{_bindir}/%{name}-wrapper
sed -i 's/^Exec=.*$/Exec=%{name}-wrapper/' \
  %{buildroot}%{_datadir}/applications/org.luanti.luanti.desktop
%suse_update_desktop_file -r org.luanti.luanti Game Simulation

# Replace fonts with symlinks (we use the system ones).
for font in Arimo-Regular Cousine-Regular DroidSansFallbackFull; do
    rm %{buildroot}%{_datadir}/%{name}/fonts/$font.ttf
    ln -s %{_datadir}/fonts/truetype/$font.ttf \
      %{buildroot}%{_datadir}/%{name}/fonts/$font.ttf
done

# Clean up files.
%fdupes %{buildroot}%{_datadir}/

install -Dpm 0644 %{SOURCE2} %{buildroot}%{_unitdir}/%{name}@.service
install -Dpm 0644 minetest.conf.example \
  %{buildroot}%{_sysconfdir}/%{name}/minetest.conf.example

cat >%{buildroot}%{_sysconfdir}/%{name}/%{name}.env.example <<%%
# mintestet options for further configuration, e.g. to set the gameid with "--gameid ..."
luanti_OPTIONS=""
%%

mkdir -p %{buildroot}%{_localstatedir}/lib/%{name}/

# Install the functional testsuite: the devtest game, the helper mod used
# by the upstream integration script and the runner.
testsdir=%{buildroot}%{_libexecdir}/%{name}-tests
install -d "$testsdir/games"
cp -a games/devtest "$testsdir/games/"
cp -a util/helper_mod "$testsdir/"
rm -f "$testsdir/games/devtest/.luacheckrc"
find "$testsdir/games" -type f -name '*.x' -exec chmod 0644 {} +
install -m 0755 util/test_multiplayer.sh "$testsdir/test_multiplayer.sh"
grep -q -- '--debugger' "$testsdir/test_multiplayer.sh" || \
  { echo "no --debugger in test_multiplayer.sh" >&2; exit 1; }
sed -i 's/ --debugger//g' "$testsdir/test_multiplayer.sh"
install -m 0755 %{SOURCE3} "$testsdir/run"
grep -q '@BINDIR@' "$testsdir/run" || \
  { echo "no @BINDIR@ in run" >&2; exit 1; }
sed -i 's|@BINDIR@|%{_bindir}|' "$testsdir/run"
%fdupes %{buildroot}%{_libexecdir}/%{name}-tests/

%find_lang luanti

%post
desktop-file-validate %{_datadir}/applications/org.luanti.luanti.desktop

%pre -n %{name}server
getent group %{name} > /dev/null || %{_sbindir}/groupadd -r %{luantigroup}
getent passwd %{name} > /dev/null || \
  %{_sbindir}/useradd -r -g %{luantigroup} -d %{_localstatedir}/lib/%{name} \
  -s /sbin/nologin -c "user for %{name}server" %{luantiuser}
%service_add_pre %{name}@.service

%post -n %{name}server
%service_add_post %{name}@.service

%preun -n %{name}server
%service_del_preun %{name}@.service

%postun -n %{name}server
%service_del_postun %{name}@.service

%files
%license LICENSE.txt
%{_bindir}/%{name}
%{_bindir}/%{name}-wrapper
%{_bindir}/minetest
%{_datadir}/applications/org.luanti.luanti.desktop
%{_datadir}/icons/hicolor/*/apps/luanti.*
%dir %{_datadir}/metainfo/
%{_datadir}/metainfo/org.luanti.luanti.metainfo.xml
%{_mandir}/man6/luanti.6%{?ext_man}

%files lang -f luanti.lang

%files -n %{name}server
%license LICENSE.txt
%{_bindir}/%{name}server
%{_bindir}/minetestserver
%attr(0755,%{luantiuser},%{luantigroup}) %{_localstatedir}/lib/%{name}/
%{_mandir}/man6/luantiserver.6%{?ext_man}
%dir %{_sysconfdir}/%{name}
%config %{_sysconfdir}/%{name}/minetest.conf.example
%config %{_sysconfdir}/%{name}/%{name}.env.example

%{_unitdir}/%{name}@.service

# script to remove symlink from file system before installing new folder
%pretrans data
if [ -L "/usr/share/luanti/client/shaders/Irrlicht" ]; then
rm /usr/share/luanti/client/shaders/Irrlicht
fi

%files data
%license LICENSE.txt
%doc .github/CONTRIBUTING.md
%doc %{_docdir}/%{name}/
%{_datadir}/%{name}/

%files tests
%license LICENSE.txt
%{_libexecdir}/%{name}-tests/

%changelog
