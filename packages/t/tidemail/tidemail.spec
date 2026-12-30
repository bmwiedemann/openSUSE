#
# spec file for package tidemail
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


Name:           tidemail
Version:        1.16.0
Release:        0
Summary:        Keyboard-driven terminal email client
License:        MIT
URL:            https://github.com/allisonhere/tidemail
Source0:        https://github.com/allisonhere/tidemail/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.gz
BuildRequires:  desktop-file-utils
# used by the CI script tests
BuildRequires:  git-core
BuildRequires:  golang(API) >= 1.26
BuildRequires:  hicolor-icon-theme
# ssh-keygen, used by the release signature tests
BuildRequires:  openssh-common
# ps, used by the password command tests
BuildRequires:  procps
%if 0%{?suse_version} >= 1600
# dbus-run-session, used by the theme watcher tests
BuildRequires:  dbus-1-daemon
%endif
# go1.27 PIE binaries crash on ppc64le at startup (SIGBUS/SIGSEGV in the
# runtime, any linkmode, with or without cgo); a normal executable works
%ifarch ppc64le
%define go_buildmode exe
%else
%define go_buildmode pie
%endif

%description
TideMail is a keyboard-first email client for the terminal. It speaks
IMAP and SMTP, supports Gmail and Outlook sign-in through OAuth, and has
a unified inbox, search, threads, contacts and themes.

%prep
%autosetup -a1

%build
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
go build -mod=vendor -buildvcs=false -trimpath -buildmode=%{go_buildmode} \
    -ldflags "-X main.version=%{version} -X 'github.com/allisonhere/tidemail/internal/update.UpdatesManagedExternally=sudo zypper update %{name}'" \
    -o %{name} .

%install
install -Dm0755 %{name} %{buildroot}%{_bindir}/%{name}
install -Dm0644 man/%{name}.1 %{buildroot}%{_mandir}/man1/%{name}.1
install -Dm0644 packaging/linux/%{name}.desktop \
    %{buildroot}%{_datadir}/applications/%{name}.desktop
install -Dm0644 images/%{name}-icon.png \
    %{buildroot}%{_datadir}/icons/hicolor/1024x1024/apps/%{name}.png

%check
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off
%ifarch %{arm}
# The internal/ui test binary is ~370 MB on armv7l and segfaults at
# startup when dynamically linked with cgo; a static (no cgo) one works.
# Only the tests are affected, the packaged binary is built as usual.
export CGO_ENABLED=0
%endif
# Skip a timing dependent test that fails randomly on slow builders:
# keystrokes can arrive before the child is ready.
# -p 1 runs one package at a time to keep the builder less loaded.
# internal/ui can take longer than go's default 10 minutes on slow armv7l
# builders.
skip='TestTerminalProgramGetsARealTerminalAndTideMailRestoresModes'
go test -mod=vendor -buildvcs=false -p 1 -timeout 30m -skip "^$skip\$" ./...
./%{name} --version
test "$(./%{name} --version)" = "%{name} %{version}"
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1%{?ext_man}
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/1024x1024/apps/%{name}.png

%changelog
