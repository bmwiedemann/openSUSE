#
# spec file for package nix
#
# Copyright (c) 2026 SUSE LLC and contributors
# Copyright (c) 2026 Eyad Issa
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


%global services nix-daemon.socket nix-daemon.service
%global testsdir %{_libexecdir}/nix-tests
%bcond_with docs
Name:           nix
Version:        2.36.1
Release:        0
Summary:        The purely functional package manager
License:        LGPL-2.1-only
URL:            https://nixos.org/
Source:         https://github.com/NixOS/nix/archive/refs/tags/%{version}/%{name}-%{version}.tar.gz
Source1:        nix.conf
Source2:        sysusers.conf
Source3:        README.SUSE
Source4:        nix-tests.run
Source5:        nix-tests.skip
Source6:        nix.rpmlintrc
Source9:        series
Patch2:         0002-restrict-nix-daemon-socket.patch
BuildRequires:  bison
BuildRequires:  boost-devel
# Needed by -Dembedded-sandbox-shell
BuildRequires:  busybox-static
BuildRequires:  cmake
BuildRequires:  curl
BuildRequires:  doxygen
BuildRequires:  fdupes
BuildRequires:  flex
BuildRequires:  gcc-c++
BuildRequires:  jq
BuildRequires:  libboost_container-devel
BuildRequires:  libboost_context-devel
BuildRequires:  libboost_coroutine-devel
BuildRequires:  libboost_iostreams-devel
BuildRequires:  libboost_url-devel
BuildRequires:  libtool
BuildRequires:  lowdown
BuildRequires:  lsof
BuildRequires:  meson
BuildRequires:  perl-DBD-SQLite
BuildRequires:  pkgconfig
BuildRequires:  sysuser-shadow
BuildRequires:  sysuser-tools
BuildRequires:  (pkgconfig(readline) or readline-devel)
BuildRequires:  cmake(toml11)
BuildRequires:  pkgconfig(bash-completion)
BuildRequires:  pkgconfig(bdw-gc)
BuildRequires:  pkgconfig(bzip2)
BuildRequires:  pkgconfig(libarchive)
BuildRequires:  pkgconfig(libblake3)
BuildRequires:  pkgconfig(libbrotlienc)
BuildRequires:  pkgconfig(libcpuid)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libgit2) >= 1.9.0
BuildRequires:  pkgconfig(libseccomp) >= 2.5.5
BuildRequires:  pkgconfig(libsodium)
BuildRequires:  pkgconfig(lowdown)
BuildRequires:  pkgconfig(mimalloc)
BuildRequires:  pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(openssl)
BuildRequires:  pkgconfig(sqlite3)
BuildRequires:  pkgconfig(systemd)
# Runtime. busybox-static is the embedded sandbox shell.
Requires:       busybox-static
Requires:       jq
%{?systemd_ordering}
%{?sysusers_requires}
%if %{with docs}
BuildRequires:  mdbook
BuildRequires:  mdbook-linkcheck
BuildRequires:  rsync
%endif

%description
Nix is a powerful package manager for Linux and other Unix systems
that makes package management reliable and reproducible.
Please refer to the Nix manual for more details.

%package devel
Summary:        The purely functional package manager
Requires:       %{name} = %{version}
Requires:       perl-base

%description devel
Nix is a powerful package manager for Linux and other Unix systems
that makes package management reliable and reproducible.
Please refer to the Nix manual for more details.

This package holds the development files for nix.

%package doc
Summary:        Documentation for the Nix package manager
Requires:       %{name} = %{version}
Supplements:    (%{name} and %{name}-devel)
BuildArch:      noarch

%description doc
Documentation for the Nix package manager.

%package bash-completion
Summary:        Bash completion for %{name}
Requires:       %{name} = %{version}
Requires:       bash-completion
Supplements:    (%{name} and bash)
BuildArch:      noarch

%description bash-completion
Bash command-line completion for the Nix package manager.

%package zsh-completion
Summary:        Zsh completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and zsh)
BuildArch:      noarch

%description zsh-completion
Zsh command-line completion for the Nix package manager.

%package fish-completion
Summary:        Fish completion for %{name}
Requires:       %{name} = %{version}
Supplements:    (%{name} and fish)
BuildArch:      noarch

%description fish-completion
Fish command-line completion for the Nix package manager.

%package tests
Summary:        Upstream functional testsuite for %{name}
Requires:       %{name} = %{version}-%{release}
Requires:       bash
Requires:       bzip2
Requires:       coreutils
Requires:       diffutils
Requires:       findutils
Requires:       gawk
Requires:       git-core
Requires:       grep
Requires:       gzip
Requires:       jq
Requires:       mercurial
Requires:       sed
Requires:       tar
Requires:       util-linux
Requires:       xz
BuildArch:      noarch

%description tests
The upstream functional testsuite for Nix. It runs the shell based
integration tests against the installed nix tools. Run
%{_libexecdir}/nix-tests/run to execute the tests.

%prep
%autosetup -p1
cp %{SOURCE3} .

%build
echo %{version} > .version

# Keep the default Nix store (/nix/store). With another path the binaries
# from the nixpkgs channels cannot be used and everything is built from source.
# https://nix.dev/manual/nix/2.28/installation/building-source

%meson \
    --localstatedir=%{_sharedstatedir}/nix \
    --libdir=%{_libdir}/nix/ \
    -Dunit-tests=false \
    -Dfunctional-tests=false \
    -Djson-schema-checks=false \
    -Dlibcmd:readline-flavor=readline \
    -Dlibstore:embedded-sandbox-shell=true \
    -Dlibstore:sandbox-shell=busybox-static \
    -Dlibstore:s3-aws-auth=disabled \
    %{?with_docs:-Ddoc-gen=true} \
    %{nil}

%meson_build

%sysusers_generate_pre %{SOURCE2} %{name} %{name}.conf

%install
%meson_install

mv %{buildroot}%{_prefix}%{_sysconfdir} %{buildroot}

# fix pkgconfig installation location
mv %{buildroot}%{_libdir}/nix/pkgconfig/ %{buildroot}%{_libdir}

%if %{with perl}
# fix perl bindings installation location
install_dir="%{buildroot}%{_prefix}/lib/perl5/vendor_perl"
mkdir -p "$install_dir"
mv %{buildroot}%{_libdir}/nix/perl5/site_perl/* "$install_dir/"
rm -rf %{buildroot}%{_libdir}/nix/perl5
%endif

# nix.conf
install -D -m 0644 -t %{buildroot}%{_sysconfdir}/%{name}/ %{SOURCE1}
# sysusers.conf
install -D -m 0644 %{SOURCE2} %{buildroot}%{_sysusersdir}/%{name}.conf

# add nix libdir to ld.so.conf.d
mkdir -p %{buildroot}%{_sysconfdir}/ld.so.conf.d
echo "%{_libdir}/nix/" > %{buildroot}/%{_sysconfdir}/ld.so.conf.d/nix.conf

install -D -m 0644 %{SOURCE3} %{buildroot}%{_localstatedir}/adm/update-messages/%{name}-security

# Deduplicate before adding the tests: their fixtures must stay separate files.
%fdupes %{buildroot}

#
# nix-tests: the upstream functional testsuite
#
testsdir=%{buildroot}%{testsdir}
functional="$testsdir/tests/functional"

# Copy the tests
install -d "$testsdir/tests" "$testsdir/scripts"
cp -a tests/functional "$testsdir/tests/"
install -m 0644 scripts/nix-profile.sh.in "$testsdir/scripts/"

# Drop what cannot run from an installed package: the two tests that need
# helper libraries we do not build, and the files only meson uses
(
    cd "$functional"
    rm -rf plugins test-libstoreconsumer nix-meson-build-support .version
    rm -f plugins.sh test-libstoreconsumer.sh meson.options common/subst-vars.sh.in
    # the runner recreates this dangling symlink in its own copy
    rm -f lang/symlink-resolution/broken
    find . -name meson.build -delete
)

# Scripts with a shebang become executable, sourced helpers do not
find "$functional" -type f -name '*.sh' | while IFS= read -r script; do
    case "$(head -n 1 "$script")" in
        '#!%{_bindir}/env bash')
            sed -i '1s|^#!%{_bindir}/env bash$|#!/bin/bash|' "$script"
            chmod 0755 "$script" ;;
        '#!/bin/bash'|'#!/bin/sh'|'#!%{_bindir}/env sh')
            chmod 0755 "$script" ;;
        *)
            chmod 0644 "$script" ;;
    esac
done
chmod 0644 "$functional"/shell.shebang.*

# Let the runner switch off the sandboxed build tests
cat >> "$functional/common/vars.sh" <<'INNEREOF'

# The distribution tools are not Nix store paths, so sandboxed builds
# cannot find a shell. Allow the runner to disable those tests.
if [[ -n "${NIX_TESTS_NO_SANDBOX:-}" ]]; then
    unset _canUseSandbox
fi
INNEREOF

# Install the runner and the skip list
sed -e "s|@BINDIR@|%{_bindir}|g" %{SOURCE4} > "$testsdir/run"
chmod 0755 "$testsdir/run"
if grep -q '@BINDIR@' "$testsdir/run"; then
    echo "unexpanded @BINDIR@ in $testsdir/run" >&2
    exit 1
fi
install -m 0644 %{SOURCE5} "$testsdir/skip.list"

# Write tests.list ("suite script" per line) from the upstream meson.build files
tests_in() {
    grep -oE "'[A-Za-z0-9._-]+\.sh'" "$1/meson.build" | tr -d "'"
}
manifest="$testsdir/tests.list"
: > "$manifest"

# the main suite
for t in $(tests_in tests/functional | grep -vE '^(plugins|test-libstoreconsumer)\.sh$'); do
    echo "main $t" >> "$manifest"
done

# one suite for each subdirectory
for suite in $(grep -oE "subdir\('[^']+'\)" tests/functional/meson.build | sed -e "s/^subdir('//" -e "s/')$//"); do
    case "$suite" in
        common|plugins|test-libstoreconsumer) continue ;;
    esac
    [ -f "tests/functional/$suite/meson.build" ] || continue
    for t in $(tests_in "tests/functional/$suite"); do
        echo "$suite $t" >> "$manifest"
    done
done

# Fail the build if a listed test is missing or the list is suspiciously short
while read -r suite t; do
    if [ "$suite" = main ]; then
        script="$functional/$t"
    else
        script="$functional/$suite/$t"
    fi
    [ -f "$script" ] || { echo "missing test $suite/$t" >&2; exit 1; }
done < "$manifest"
[ "$(wc -l < "$manifest")" -gt 100 ] || { echo "too few tests in $manifest" >&2; exit 1; }

%check
%meson_test

%pre -f %{name}.pre
%service_add_pre %{services}

%preun
%service_del_preun %{services}

%post
%tmpfiles_create %{_tmpfilesdir}/nix-daemon.conf
%service_add_post %{services}
%{ldconfig}

%postun
%service_del_postun %{services}
%{ldconfig}

%files
%license COPYING
%{_localstatedir}/adm/update-messages/%{name}-security
%doc doc/manual/source/release-notes/rl-2.36.md
%doc CONTRIBUTING.md README.md README.SUSE
# config files
%config(noreplace) %{_sysconfdir}/nix/
%config %{_sysconfdir}/profile.d/nix-daemon.fish
%config %{_sysconfdir}/profile.d/nix-daemon.sh
%config %{_sysconfdir}/profile.d/nix.fish
%config %{_sysconfdir}/profile.d/nix.sh
# binaries
%{_bindir}/nix*
%{_libexecdir}/nix-nswrapper
# systemd
%{_unitdir}/nix*
%{_tmpfilesdir}/nix-daemon.conf
%{_sysusersdir}/%{name}.conf
# libraries
%{_libexecdir}/nix/
%{_libdir}/nix
%config %{_sysconfdir}/ld.so.conf.d/nix.conf
# custom nix root dir
%ghost %dir %attr(755,root,root) /nix
%ghost %dir %attr(755,root,root) /nix%{_localstatedir}
%ghost %dir %attr(755,root,root) /nix%{_localstatedir}/nix
%ghost %dir %attr(750,root,nix-users) /nix%{_localstatedir}/nix/daemon-socket
%ghost %dir %attr(755,root,root) /nix%{_localstatedir}/nix/builds
# manual
%if %{with docs}
%{_mandir}/man?/nix*
%endif

%if %{with docs}
%files doc
%{_datadir}/doc/nix/
%endif

%files devel
%{_includedir}/nix*.h
%{_includedir}/nix*.hh
%{_includedir}/nix/
%{_includedir}/nix_api_store/
%{_libdir}/pkgconfig/nix*

%if %{with perl}
# perl bindings
%{perl_vendorarch}/Nix
%dir %{perl_vendorarch}/auto
%{perl_vendorarch}/auto/Nix
%endif

%files bash-completion
%{_datadir}/bash-completion/completions/nix

%files zsh-completion
%{_datadir}/zsh/site-functions/_nix
%{_datadir}/zsh/site-functions/run-help-nix

%files fish-completion
%dir %{_datadir}/fish/
%dir %{_datadir}/fish/vendor_completions.d
%{_datadir}/fish/vendor_completions.d/nix.fish

%files tests
%dir %{testsdir}
%dir %{testsdir}/scripts
%dir %{testsdir}/tests
%{testsdir}/run
%{testsdir}/skip.list
%{testsdir}/tests.list
%{testsdir}/scripts/nix-profile.sh.in
%{testsdir}/tests/functional/

%changelog
