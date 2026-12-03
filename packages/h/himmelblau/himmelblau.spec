#
# spec file for package himmelblau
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


%define chrome_nm_dir       %{_sysconfdir}/opt/chrome/native-messaging-hosts
%define chromium_nm_dir     %{_sysconfdir}/chromium/native-messaging-hosts
%define chrome_policy_dir   %{_sysconfdir}/opt/chrome/policies/managed
%define chromium_policy_dir %{_sysconfdir}/chromium/policies/managed
%define chrome_ext_dir      %{_datadir}/google-chrome/extensions

%if %{defined _distconfdir}
%define sshd_config_dir     %{_distconfdir}/ssh/sshd_config.d
%else
%define sshd_config_dir     %{_sysconfdir}/ssh/sshd_config.d
%endif

# nsswitch-config is only available in Tumbleweed
%if 0%{?suse_version} >= 1699
%bcond_without nsswitch_config
%else
%bcond_with nsswitch_config
%endif

%global selinuxtype targeted
%global modulename  himmelblaud
# enable selinux for Tumbleweed, SLE-16 and Leap 16
%if 0%{?suse_version} >= 1600
%bcond_without selinux
%else
%bcond_with selinux
%endif

Name:           himmelblau
Version:        4.0.9+git0.ed504443
Release:        0
Summary:        Interoperability suite for Microsoft Azure Entra Id
License:        GPL-3.0-or-later
URL:            https://github.com/himmelblau-idm/himmelblau
Source:         %{name}-%{version}.tar.bz2
Source1:        vendor.tar.zst
Source2:        cargo_config
Source3:        nsswitch-himmelblau.conf
Source4:        README.SUSE
Source5:        01-himmelblau-qr-greeter
Source6:        himmelblau-rpmlintrc
Source7:        himmelblau-sso-policies
# Select the Python interpreter with the PYTHON environment variable
Patch0:         himmelblau-python-env.patch
# PATCH-FIX-OPENSUSE himmelblau-qr-greeter-gnome51.patch -- Allow the QR greeter extension to load in GNOME Shell 51
Patch1:         himmelblau-qr-greeter-gnome51.patch
BuildRequires:  ca-certificates
BuildRequires:  ca-certificates-mozilla
BuildRequires:  cargo >= 1.93
BuildRequires:  cargo-packaging
BuildRequires:  clang
BuildRequires:  clang-devel
BuildRequires:  cmake
BuildRequires:  dbus-1-devel
BuildRequires:  dconf
BuildRequires:  fdupes
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  gettext
BuildRequires:  hicolor-icon-theme
BuildRequires:  krb5-devel
BuildRequires:  libcap-devel
BuildRequires:  libudev-devel
BuildRequires:  libunistring-devel
BuildRequires:  make
BuildRequires:  nodejs-default
BuildRequires:  openssh-server
BuildRequires:  openssl-devel
BuildRequires:  pam-devel
BuildRequires:  patchelf
BuildRequires:  pcre2-devel
BuildRequires:  pkg-config
%if 0%{?suse_version} < 1600
# SLE 15.x ships Python 3.6; gen_param_code.py requires Python 3.9+ for dataclasses + PEP 585
BuildRequires:  python311-base
%define build_python %{_bindir}/python3.11
%else
BuildRequires:  python3
%define build_python %{_bindir}/python3
%endif
BuildRequires:  sqlite3-devel
BuildRequires:  systemd-rpm-macros
BuildRequires:  tpm2-0-tss-devel
%if %{with selinux}
BuildRequires:  selinux-policy-devel
BuildRequires:  selinux-policy-targeted
BuildRequires:  selinux-tools
Requires:       (%{name}-selinux if selinux-policy-base)
%endif
ExclusiveArch:  %{rust_tier1_arches}
%{?systemd_ordering}
Recommends:     krb5
Recommends:     libnss_himmelblau2
Recommends:     pam-himmelblau
Recommends:     system-user-tss
Recommends:     tpm2.0-tools
Suggests:       himmelblau-sso

%description
Himmelblau is an interoperability suite for Microsoft Azure Entra Id
and Intune, which allows users to sign into a Linux machine using Azure
Entra Id credentials.

%if %{with selinux}
%package -n himmelblau-selinux
Summary:        SELinux policy for Himmelblau
Requires:       %{name} = %{version}
BuildArch:      noarch
%{selinux_requires}

%description -n himmelblau-selinux
SELinux policy module for Himmelblau, an interoperability suite for
Microsoft Azure Entra Id and Intune.
%endif

%package -n pam-himmelblau
Summary:        Azure Entra Id authentication PAM module
Requires:       %{name} = %{version}
Requires(post): pam-config >= 2.14
Requires(preun): pam-config >= 2.14
Suggests:       himmelblau-qr-greeter

%description -n pam-himmelblau
Himmelblau is an interoperability suite for Microsoft Azure Entra Id
and Intune, which allows users to sign into a Linux machine using Azure
Entra Id credentials.

%package -n libnss_himmelblau2
Summary:        Azure Entra Id authentication NSS module
Requires:       %{name} = %{version}
%if %{with nsswitch_config}
Requires(post): nsswitch-config
Requires(postun): nsswitch-config
%endif
Provides:       nss-himmelblau

%description -n libnss_himmelblau2
Himmelblau is an interoperability suite for Microsoft Azure Entra Id
and Intune, which allows users to sign into a Linux machine using Azure
Entra Id credentials.

%package -n himmelblau-sshd-config
Summary:        Azure Entra Id SSHD Configuration
Requires:       %{name} = %{version}
Requires:       openssh-server
Supplements:    (pam-himmelblau and openssh-server)
BuildArch:      noarch

%description -n himmelblau-sshd-config
Himmelblau is an interoperability suite for Microsoft Azure Entra Id
and Intune, which allows users to sign into a Linux machine using Azure
Entra Id credentials.

%package -n himmelblau-broker
Summary:        Azure Entra Id Browser broker service
Requires:       %{name} = %{version}
Provides:       microsoft-identity-broker

%description -n himmelblau-broker
Himmelblau Broker provides Azure Entra Id browser broker service functionality.
It enables communication between the browser and the authentication backend,
enabling single sign-on and other authentication features.

%package -n himmelblau-sso
Summary:        Azure Entra Id Browser SSO
Requires:       %{name} = %{version}
Requires:       hicolor-icon-theme
Requires:       himmelblau-broker
Recommends:     curl
Recommends:     himmelblau-sso-policies
Recommends:     jq
Recommends:     libfuse2
Supplements:    (MozillaFirefox and himmelblau)
Supplements:    (chromium and himmelblau)
Supplements:    (google-chrome-stable and himmelblau)
Supplements:    (microsoft-edge-stable and himmelblau)

%description -n himmelblau-sso
Himmelblau SSO provides Azure Entra Id browser single sign-on via
Firefox, Chromium, Google Chrome, and Microsoft Edge (where installed),
using native messaging and managed browser policies. It also provides
web apps for common Office 365 applications (Teams, Outlook, etc).

%package -n himmelblau-sso-policies
Summary:        Browser policy files for Himmelblau SSO
Requires:       jq
Recommends:     himmelblau-sso
BuildArch:      noarch

%description -n himmelblau-sso-policies
Browser policy configuration files for Himmelblau SSO. This package
installs policy files that automatically configure Chrome and Chromium
to install the required browser extension for SSO functionality.

Firefox and Thunderbird read a single policies.json file. The script
himmelblau-sso-policies merges the extension into it, or removes it, when
run by the administrator. Examples are installed in the documentation
directory.

%package -n himmelblau-qr-greeter
Summary:        Azure Entra Id DAG URL QR code GNOME Shell extension
Requires:       %{name} = %{version}
Requires:       gnome-shell
Requires(post): dconf
Requires(postun): dconf
BuildArch:      noarch

%description -n himmelblau-qr-greeter
GNOME Shell extension that adds a QR code to authentication prompts
when a MS DAG URL is detected.

%prep
%autosetup -a1 -p1
cp %{SOURCE4} .

%build
export PYTHON=%{build_python}
make rpm-servicefiles
%if %{without selinux}
export HIMMELBLAU_ALLOW_MISSING_SELINUX=1
%endif
%{cargo_build} --workspace --exclude himmelblau-fuzz
$PYTHON scripts/i18n-compile --profile release
%if %{with selinux}
make -C src/selinux/src -f %{_datadir}/selinux/devel/Makefile %{modulename}.pp
bzip2 -9 src/selinux/src/%{modulename}.pp
%endif

%check
export PYTHON=%{build_python}
%if %{without selinux}
export HIMMELBLAU_ALLOW_MISSING_SELINUX=1
%endif
%{cargo_test} --workspace --exclude himmelblau-fuzz

%install
# NSS
patchelf --set-soname libnss_himmelblau.so.2 target/release/libnss_himmelblau.so
install -D -m 0755 target/release/libnss_himmelblau.so %{buildroot}%{_libdir}/libnss_himmelblau.so.2
install -D -m 0644 src/nss/src/nss-himmelblau.tmpfiles.conf %{buildroot}%{_tmpfilesdir}/nss-himmelblau.conf
%if %{with nsswitch_config}
install -D -m 0644 %{SOURCE3} %{buildroot}%{_datadir}/nsswitch.conf.d/50-himmelblau.conf
%endif

# PAM
install -D -m 0755 target/release/libpam_himmelblau.so %{buildroot}%{_pam_moduledir}/pam_himmelblau.so
install -D -m 0644 platform/opensuse/pam-config %{buildroot}%{_prefix}/lib/pam-config.d/himmelblau.conf
install -D -m 0644 platform/opensuse/pam-config-unseal %{buildroot}%{_prefix}/lib/pam-config.d/himmelblau-unseal.conf

# Himmelblau
install -D -m 0755 -t %{buildroot}%{_sbindir} target/release/himmelblaud target/release/himmelblaud_tasks
install -D -m 0755 -t %{buildroot}%{_bindir} target/release/aad-tool
install -D -m 0755 -t %{buildroot}%{_libexecdir} src/daemon/scripts/himmelblau-init-hsm-pin
install -D -m 0644 -t %{buildroot}%{_unitdir} \
    platform/opensuse/himmelblaud.service \
    platform/opensuse/himmelblaud-tasks.service \
    platform/opensuse/himmelblaud.socket \
    platform/opensuse/himmelblaud-tasks.socket \
    platform/opensuse/himmelblaud-broker.socket \
    platform/opensuse/himmelblau-hsm-pin-init.service
install -D -m 0644 -t %{buildroot}%{_userunitdir} \
    platform/opensuse/himmelblau-compliance-check.service \
    platform/opensuse/himmelblau-compliance-check.timer
install -D -m 0644 src/config/gdm3_service_override.conf %{buildroot}%{_unitdir}/display-manager.service.d/override.conf
install -D -m 0644 target/config/himmelblau.conf.example %{buildroot}%{_prefix}/lib/himmelblau/himmelblau.conf
install -D -m 0644 src/daemon/src/himmelblau-policies.tmpfiles.conf %{buildroot}%{_tmpfilesdir}/himmelblau-policies.conf
install -D -m 0644 -t %{buildroot}%{_mandir}/man1 man/man1/aad-tool.1
install -D -m 0644 -t %{buildroot}%{_mandir}/man5 man/man5/himmelblau.conf.5
install -D -m 0644 -t %{buildroot}%{_mandir}/man8 man/man8/himmelblaud.8 man/man8/himmelblaud_tasks.8
%if %{with selinux}
install -D -m 0644 src/selinux/src/%{modulename}.pp.bz2 %{buildroot}%{_datadir}/selinux/packages/%{selinuxtype}/%{modulename}.pp.bz2
%endif

install -d %{buildroot}%{_datadir}/locale
cp -a target/release/locale/. %{buildroot}%{_datadir}/locale/
find %{buildroot}%{_datadir}/locale -type f -exec chmod 0644 {} +

# Aliases for bare language codes that have no catalog of their own
install -D -m 0644 target/release/locale/pt_BR/LC_MESSAGES/himmelblau.mo   %{buildroot}%{_datadir}/locale/pt/LC_MESSAGES/himmelblau.mo
install -D -m 0644 target/release/locale/sr@latin/LC_MESSAGES/himmelblau.mo   %{buildroot}%{_datadir}/locale/sr/LC_MESSAGES/himmelblau.mo
%fdupes %{buildroot}%{_datadir}/locale

%find_lang himmelblau

# SSHD Config
install -D -m 0644 platform/el/sshd_config %{buildroot}%{sshd_config_dir}/30-himmelblau.conf

# Broker
install -D -m 0755 target/release/broker %{buildroot}%{_sbindir}/himmelblau_broker
install -D -m 0644 -t %{buildroot}%{_datadir}/dbus-1/services src/broker/platform/com.microsoft.identity.broker1.service
install -D -m 0644 -t %{buildroot}%{_userunitdir} src/broker/platform/himmelblau-broker.service

# Single Sign On
install -D -m 0755 target/release/linux-entra-sso %{buildroot}%{_bindir}/linux-entra-sso
install -D -m 0755 src/o365/src/o365.sh %{buildroot}%{_bindir}/o365
install -D -m 0755 src/o365/src/o365-multi.sh %{buildroot}%{_bindir}/o365-multi
install -D -m 0755 src/o365/src/o365-url-handler.sh %{buildroot}%{_bindir}/o365-url-handler
install -D -m 0644 -t %{buildroot}%{_datadir}/applications src/o365/generated/*.desktop
install -D -m 0644 -t %{buildroot}%{_datadir}/icons/hicolor/256x256/apps src/o365/src/*.png
install -D -m 0644 -t %{buildroot}%{_libdir}/mozilla/native-messaging-hosts src/sso/src/firefox/linux_entra_sso.json
install -D -m 0644 -t %{buildroot}%{chrome_nm_dir} src/sso/src/chrome/linux_entra_sso.json
install -D -m 0644 -t %{buildroot}%{chromium_nm_dir} src/sso/src/chrome/linux_entra_sso.json
install -D -m 0644 src/sso/src/chrome/extension.json %{buildroot}%{chrome_ext_dir}/jlnfnnolkbjieggibinobhkjdfbpcohn.json
# The dependency generator does not resolve the interpreter of "env" scripts
sed -i '1s|^#!/usr/bin/env bash$|#!/bin/bash|' %{buildroot}%{_bindir}/o365 %{buildroot}%{_bindir}/o365-multi %{buildroot}%{_bindir}/o365-url-handler

# SSO Policies
install -D -m 0644 src/sso-policies/src/chrome/policies.json %{buildroot}%{chrome_policy_dir}/himmelblau.json
install -D -m 0644 src/sso-policies/src/chrome/policies.json %{buildroot}%{chromium_policy_dir}/himmelblau.json
install -D -m 0644 src/sso-policies/src/firefox/policies.json %{buildroot}%{_docdir}/himmelblau-sso-policies/firefox-policies.json.example
install -D -m 0644 src/sso-policies/src/thunderbird/policies.json %{buildroot}%{_docdir}/himmelblau-sso-policies/thunderbird-policies.json.example
install -D -m 0755 %{SOURCE7} %{buildroot}%{_libexecdir}/himmelblau/sso-policies

# QR Greeter
install -D -m 0644 %{SOURCE5} %{buildroot}%{_sysconfdir}/dconf/db/gdm.d/01-himmelblau-qr-greeter
install -D -m 0644 %{SOURCE5} %{buildroot}%{_sysconfdir}/dconf/db/local.d/01-himmelblau-qr-greeter
install -D -m 0644 -t %{buildroot}%{_datadir}/gnome-shell/extensions/qr-greeter@himmelblau-idm.org \
    target/release/qr-greeter-build/qr-greeter@himmelblau-idm.org/*
# The build directory also contains the files used to test the extension
rm -f %{buildroot}%{_datadir}/gnome-shell/extensions/qr-greeter@himmelblau-idm.org/package.json \
    %{buildroot}%{_datadir}/gnome-shell/extensions/qr-greeter@himmelblau-idm.org/*.test.js

%post -n libnss_himmelblau2
%ldconfig

# Ensure cache directory is created immediately after installation
%tmpfiles_create %{_tmpfilesdir}/nss-himmelblau.conf

%if %{with nsswitch_config}
# Merge the snippet shipped by this package into /etc/nsswitch.conf. An nsswitch.conf
# managed by the administrator is left untouched.
if [ ! -e /etc/nsswitch.conf ] || nsswitch-config --is_generated >/dev/null 2>&1; then
    nsswitch-config >/dev/null 2>&1 || :
fi
%endif

%postun -n libnss_himmelblau2
%ldconfig

%if %{with nsswitch_config}
# Regenerate nsswitch.conf without the snippet of this package
if [ "$1" -eq 0 ] && [ -e /etc/nsswitch.conf ] && nsswitch-config --is_generated >/dev/null 2>&1; then
    nsswitch-config >/dev/null 2>&1 || :
fi
%endif

%post -n pam-himmelblau
# Only enable on first install, to not overwrite changes done by the administrator
if [ "$1" -eq 1 ]; then
    pam-config -a --himmelblau >/dev/null 2>&1 || :
fi

%postun -n pam-himmelblau
if [ "${1:-1}" = "0" ]; then
    SYSTEMD_USER_OVERRIDE="/etc/pam.d/systemd-user"
    SYSTEMD_USER_MARKER="# Managed by pam-himmelblau: systemd-user NSS account workaround"
    if [ -f "$SYSTEMD_USER_OVERRIDE" ] && grep -qxF "$SYSTEMD_USER_MARKER" "$SYSTEMD_USER_OVERRIDE"; then
        rm -f "$SYSTEMD_USER_OVERRIDE"
    fi
fi

%preun -n pam-himmelblau
# Remove the module from the PAM stacks on erase. This has to happen before the
# files are removed, as the pam-config module definitions are shipped in this package.
if [ "$1" -eq 0 ]; then
    pam-config -d --himmelblau_unseal >/dev/null 2>&1 || :
    pam-config -d --himmelblau >/dev/null 2>&1 || :
fi

%post
# Ensure cache directory is created with correct permissions
%tmpfiles_create %{_tmpfilesdir}/himmelblau-policies.conf

# Presets the units; the restart on upgrade is done in the postun scriptlet.
%systemd_post himmelblaud.service himmelblaud.socket himmelblaud-tasks.service himmelblaud-tasks.socket himmelblaud-broker.socket himmelblau-hsm-pin-init.service
%systemd_user_post himmelblau-compliance-check.timer

%postun
# Restarting on upgrade is done here (not in the post scriptlet) to avoid a double restart.
%systemd_postun_with_restart himmelblaud.service himmelblaud.socket himmelblaud-tasks.service himmelblaud-tasks.socket himmelblaud-broker.socket himmelblau-hsm-pin-init.service

%pre
%systemd_pre himmelblaud.service himmelblaud.socket himmelblaud-tasks.service himmelblaud-tasks.socket himmelblaud-broker.socket himmelblau-hsm-pin-init.service

# Prepare for the migration of himmelblau.conf to /usr/lib/himmelblau: save any old .rpmsave
test -f /etc/himmelblau/himmelblau.conf.rpmsave && mv -v /etc/himmelblau/himmelblau.conf.rpmsave /etc/himmelblau/himmelblau.conf.rpmsave.old || :

%preun
%systemd_preun himmelblaud.service himmelblaud.socket himmelblaud-tasks.service himmelblaud-tasks.socket himmelblaud-broker.socket himmelblau-hsm-pin-init.service
%systemd_user_preun himmelblau-compliance-check.timer

%posttrans
config_file="/etc/himmelblau/himmelblau.conf"
saved_config="${config_file}.rpmsave"

# Versions up to 3.x owned /etc/himmelblau/himmelblau.conf. RPM creates .rpmsave after the
# post scriptlet when that modified config is removed during an upgrade, so recover the
# previous local configuration at transaction end.
if [ -f "$saved_config" ] && [ ! -e "$config_file" ] && [ ! -L "$config_file" ]; then
    echo "Restoring Himmelblau configuration from $saved_config"
    if mv -- "$saved_config" "$config_file"; then
        if command -v systemctl >/dev/null 2>&1; then
            systemctl try-restart himmelblaud.service himmelblaud-tasks.service 2>/dev/null || :
        fi
    else
        echo "Failed to restore Himmelblau configuration from $saved_config" >&2
    fi
fi

%if %{with selinux}
%pre -n himmelblau-selinux
%selinux_relabel_pre -s %{selinuxtype}

%post -n himmelblau-selinux
%selinux_modules_install -s %{selinuxtype} -p 200 %{_datadir}/selinux/packages/%{selinuxtype}/%{modulename}.pp.bz2
%selinux_relabel_post -s %{selinuxtype}

# The daemons need a restart to run in the himmelblaud_t domain. This is a
# no-op if the units are not installed or running yet.
if [ "$1" -le 1 ]; then
    %systemd_postun_with_restart himmelblaud.service himmelblaud-tasks.service
fi

%postun -n himmelblau-selinux
if [ $1 -eq 0 ]; then
    %selinux_modules_uninstall -s %{selinuxtype} -p 200 %{modulename}
    %selinux_relabel_post -s %{selinuxtype}
fi
%endif

%post -n himmelblau-sshd-config
# Make the drop-in take effect if sshd is running
if [ -d /run/systemd/system ]; then
    systemctl try-reload-or-restart sshd.service >/dev/null 2>&1 || :
fi

%postun -n himmelblau-sshd-config
if [ "$1" -eq 0 ] && [ -d /run/systemd/system ]; then
    systemctl try-reload-or-restart sshd.service >/dev/null 2>&1 || :
fi

%post -n himmelblau-broker
# Reload and restart of user managers is handled by the systemd file
# triggers at the end of the transaction.
%systemd_user_post himmelblau-broker.service

%postun -n himmelblau-broker
# Restarting on upgrade is done here (not in the post scriptlet) to avoid a double restart.
%systemd_user_postun_with_restart himmelblau-broker.service

%pre -n himmelblau-broker
%systemd_user_pre himmelblau-broker.service

%preun -n himmelblau-broker
%systemd_user_preun himmelblau-broker.service

%post -n himmelblau-qr-greeter
# The profile of gdm shipped by gdm has no system database. Add one for the login
# screen. The database files are packaged, the profiles may be owned by the admin.
if [ ! -f /etc/dconf/profile/gdm ]; then
    mkdir -p /etc/dconf/profile
    cat > /etc/dconf/profile/gdm << 'EOF'
user-db:user
system-db:gdm
file-db:/usr/share/gdm/greeter-dconf-defaults
EOF
fi

# Enable the extension for the lock screen, which runs in the session of the user
if [ ! -f /etc/dconf/profile/user ]; then
    mkdir -p /etc/dconf/profile
    cat > /etc/dconf/profile/user << 'EOF'
user-db:user
system-db:local
EOF
fi

dconf update || :

%postun -n himmelblau-qr-greeter
if [ "$1" -eq 0 ]; then
    dconf update || :
fi

%files -f himmelblau.lang
%license LICENSE
%doc README.md README.SUSE target/config/himmelblau.conf.example
%dir %{_prefix}/lib/himmelblau
%ghost %dir %attr(0600,root,root) %{_localstatedir}/cache/himmelblau-policies
%dir %{_unitdir}/display-manager.service.d
%{_prefix}/lib/himmelblau/himmelblau.conf
%{_unitdir}/display-manager.service.d/override.conf
%{_bindir}/aad-tool
%{_unitdir}/himmelblaud-tasks.service
%{_unitdir}/himmelblaud.service
%{_unitdir}/himmelblaud.socket
%{_unitdir}/himmelblaud-tasks.socket
%{_unitdir}/himmelblaud-broker.socket
%{_unitdir}/himmelblau-hsm-pin-init.service
%{_userunitdir}/himmelblau-compliance-check.service
%{_userunitdir}/himmelblau-compliance-check.timer
%{_libexecdir}/himmelblau-init-hsm-pin
%{_sbindir}/himmelblaud
%{_sbindir}/himmelblaud_tasks
%{_mandir}/man1/aad-tool.1*
%{_mandir}/man5/himmelblau.conf.5*
%{_mandir}/man8/himmelblaud.8*
%{_mandir}/man8/himmelblaud_tasks.8*
%{_tmpfilesdir}/himmelblau-policies.conf

%if %{with selinux}
%files -n himmelblau-selinux
%license LICENSE
%{_datadir}/selinux/packages/%{selinuxtype}/%{modulename}.pp.bz2
%ghost %verify(not md5 size mtime) %{_selinux_store_path}/%{selinuxtype}/active/modules/200/%{modulename}
%endif

%files -n libnss_himmelblau2
%license LICENSE
%dir %{_tmpfilesdir}
%{_libdir}/libnss_himmelblau.so.2
%{_tmpfilesdir}/nss-himmelblau.conf
%if %{with nsswitch_config}
%{_datadir}/nsswitch.conf.d/50-himmelblau.conf
%endif
%ghost %dir %attr(0755,root,root) %{_localstatedir}/cache/nss-himmelblau

%files -n pam-himmelblau
%license LICENSE
%dir %{_prefix}/lib/pam-config.d
%{_pam_moduledir}/pam_himmelblau.so
%{_prefix}/lib/pam-config.d/himmelblau.conf
%{_prefix}/lib/pam-config.d/himmelblau-unseal.conf

%files -n himmelblau-sshd-config
%license LICENSE
%if %{defined _distconfdir}
%{sshd_config_dir}/30-himmelblau.conf
%else
%config(noreplace) %{sshd_config_dir}/30-himmelblau.conf
%endif

%files -n himmelblau-broker
%license LICENSE
%{_sbindir}/himmelblau_broker
%{_datadir}/dbus-1/services/com.microsoft.identity.broker1.service
%{_userunitdir}/himmelblau-broker.service

%files -n himmelblau-sso
%license LICENSE
%dir %{_libdir}/mozilla
%dir %{_libdir}/mozilla/native-messaging-hosts
%dir %{_sysconfdir}/chromium
%dir %{_datadir}/google-chrome
%dir %{chrome_nm_dir}
%dir %{chromium_nm_dir}
%dir %{chrome_ext_dir}
%{_bindir}/o365
%{_bindir}/o365-multi
%{_bindir}/o365-url-handler
%{_datadir}/applications/*.desktop
%{_datadir}/icons/hicolor/256x256/apps/*.png
%{_bindir}/linux-entra-sso
%{_libdir}/mozilla/native-messaging-hosts/linux_entra_sso.json
%config(noreplace) %{chrome_nm_dir}/linux_entra_sso.json
%config(noreplace) %{chromium_nm_dir}/linux_entra_sso.json
%{chrome_ext_dir}/jlnfnnolkbjieggibinobhkjdfbpcohn.json

%files -n himmelblau-sso-policies
%license LICENSE
%dir %{_sysconfdir}/chromium/policies
%dir %{_sysconfdir}/opt/chrome
%dir %{_sysconfdir}/opt/chrome/policies
%dir %attr(0555,root,root) %{chrome_policy_dir}
%dir %attr(0555,root,root) %{chromium_policy_dir}
%dir %{_docdir}/himmelblau-sso-policies
%dir %{_libexecdir}/himmelblau
%{_libexecdir}/himmelblau/sso-policies
%config(noreplace) %{chrome_policy_dir}/himmelblau.json
%config(noreplace) %{chromium_policy_dir}/himmelblau.json
%{_docdir}/himmelblau-sso-policies/firefox-policies.json.example
%{_docdir}/himmelblau-sso-policies/thunderbird-policies.json.example

%files -n himmelblau-qr-greeter
%license LICENSE
%dir %{_sysconfdir}/dconf/db/gdm.d
%config(noreplace) %{_sysconfdir}/dconf/db/gdm.d/01-himmelblau-qr-greeter
%dir %{_sysconfdir}/dconf/db/local.d
%config(noreplace) %{_sysconfdir}/dconf/db/local.d/01-himmelblau-qr-greeter
%dir %{_datadir}/gnome-shell
%dir %{_datadir}/gnome-shell/extensions
%{_datadir}/gnome-shell/extensions/qr-greeter@himmelblau-idm.org/

%changelog
