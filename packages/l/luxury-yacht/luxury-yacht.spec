#
# spec file for package luxury-yacht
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


# cgo reads type information from the DWARF of compiled C objects, which
# LTO objects do not carry.
%define _lto_cflags %{nil}
# Error reporting DSNs of the official release builds; check them again on
# every version update (strings luxury-yacht | grep ingest.*sentry.io).
%define sentry_backend_dsn https://3755f60e29d6fa32fbf1884060d25d23@o4511785629253632.ingest.us.sentry.io/4511785635676160
%define sentry_frontend_dsn https://4436a2759404485dca444a5e67df9d2f@o4511785629253632.ingest.us.sentry.io/4511833828098048
%define appstream_id app.luxury_yacht.LuxuryYacht
Name:           luxury-yacht
Version:        2.15.1
Release:        0
Summary:        Desktop application for managing Kubernetes clusters
# Upstream ships the GPLv3 text in LICENSE without SPDX headers or an
# "or later" statement, so GPL-3.0-only. The rest covers the Go modules
# linked into the binary and the production npm packages bundled into the
# embedded frontend.
License:        GPL-3.0-only AND 0BSD AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND ISC AND MIT AND MPL-2.0
URL:            https://luxury-yacht.app
Source0:        https://github.com/luxury-yacht/app/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
Source1:        vendor.tar.gz
# frontend/package{,-lock}.json from Source0 without the lint, typecheck and
# Storybook tools or other platforms' binaries; regenerate with Source98.
# The lockfile is the input for the node_modules service.
Source10:       package-lock.json
# OBS unpacks node_modules.obscpio into the Source10000+ tarballs listed here.
Source11:       node_modules.spec.inc
Source12:       package.json
Source98:       prune-node-deps.sh
BuildRequires:  AppStream
BuildRequires:  ImageMagick
BuildRequires:  desktop-file-utils
BuildRequires:  golang(API) >= 1.27
BuildRequires:  hicolor-icon-theme
BuildRequires:  local-npm-registry
BuildRequires:  nodejs26
BuildRequires:  npm26
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(gtk4)
BuildRequires:  pkgconfig(webkitgtk-6.0)
BuildRequires:  pkgconfig(x11)
# The frontend build runs rolldown, oxc-parser and lightningcss, whose native
# npm bindings are only vendored for x86_64 and aarch64 (see Source98).
ExclusiveArch:  x86_64 aarch64
%include %{_sourcedir}/node_modules.spec.inc

%description
Luxury Yacht is a desktop application for managing Kubernetes clusters
with a graphical interface. It picks up the clusters from existing
kubeconfig files and lets you browse and edit resources, view and search
pod logs, open shells and debug containers, forward ports, copy files to
and from containers and compare objects across clusters. It also shows
object relationship maps, a view of resources that need attention, and
supports workspaces, multiple windows and per-cluster color themes.

This build disables the built-in self-updater (updates come through the
package manager). Error reporting to the upstream Sentry project is on by
default, as in the official builds; it can be turned off in Settings,
Data Management, Telemetry, Error Reporting. See PRIVACY.md for what is
sent.

%prep
%autosetup -a1 -n app-%{version}
cp %{SOURCE10} %{SOURCE12} frontend/
pushd frontend
# The prebuilt native bindings of rolldown, oxc-parser and lightningcss from
# npm only run during vite build and vitest; none of them is installed.
local-npm-registry %{_sourcedir} install --include=dev --include=peer --ignore-scripts
popd

%build
# Build metadata normally comes from `go run ./cmd/project build-metadata`,
# which stamps the current time. Use SOURCE_DATE_EPOCH instead and leave out
# the updater targets so self-update stays off. The Sentry DSNs are the ones
# upstream builds into its release binaries (kept on at upstream's request).
# SENTRY_AUTH_TOKEN is not set, so no source maps are uploaded.
cat > backend/buildinfo/generated.json <<EOF
{
  "version": "v%{version}",
  "buildTime": "$(date -u -d "@${SOURCE_DATE_EPOCH}" +%%Y-%%m-%%dT%%H:%%M:%%SZ)",
  "gitCommit": "v%{version}",
  "isBeta": false,
  "betaExpiry": "",
  "sentryDsn": "%{sentry_backend_dsn}"
}
EOF

pushd frontend
SENTRY_FRONTEND_DSN="%{sentry_frontend_dsn}" npm run build
popd

export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off CGO_ENABLED=1
# Build the cgo parts (Wails GTK/WebKit glue) with the distribution flags.
export CGO_CFLAGS="%{optflags}" CGO_CXXFLAGS="%{optflags}" CGO_LDFLAGS="%{?build_ldflags}"
export GOFLAGS="-mod=vendor -buildvcs=false -trimpath"
go build -tags production -buildmode=pie -o %{name} .

# The packaged desktop entry, generated the same way as upstream's.
sed -e 's|__APP_NAME__|Luxury Yacht|' \
    -e 's|__APP_DESCRIPTION__|Manage Kubernetes clusters and resources|' \
    -e 's|%{_prefix}/local/bin/__APP_BINARY_NAME__|%{name}|' \
    -e 's|__APP_BINARY_NAME__|%{name}|g' \
    -e '/^#/d' -e '/^[[:space:]]*$/d' \
    build/linux/desktop > %{name}.desktop
# The AppStream metadata, likewise.
sed -e 's|__APP_NAME__|Luxury Yacht|' \
    -e 's|__APP_COMPANY__|Luxury Yacht|' \
    -e 's|__APP_BINARY_NAME__|%{name}|g' \
    build/linux/metainfo.xml > %{appstream_id}.metainfo.xml

%install
install -Dm0755 %{name} %{buildroot}%{_bindir}/%{name}
install -Dm0644 %{name}.desktop %{buildroot}%{_datadir}/applications/%{name}.desktop
for size in 256 512; do
    install -d %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps
    magick build/appicon.png -resize ${size}x${size} \
        %{buildroot}%{_datadir}/icons/hicolor/${size}x${size}/apps/%{name}.png
done
# Marks the installation as package-managed, as in upstream's RPM; the app
# then leaves updates to the package manager.
install -d %{buildroot}%{_datadir}/%{name}
sed -e 's|__APP_IDENTIFIER__|app.luxury-yacht.desktop|' \
    build/linux/nfpm/install-rpm.json > %{buildroot}%{_datadir}/%{name}/install.json
install -Dm0644 %{appstream_id}.metainfo.xml \
    %{buildroot}%{_datadir}/metainfo/%{appstream_id}.metainfo.xml

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/%{name}.desktop
# checks the file name and the desktop entry too
appstreamcli validate-tree --no-net %{buildroot}
# Run the tests the way upstream CI does: without -trimpath, because several
# tests locate source files through runtime.Caller, and without the
# production tag. Upstream never has buildinfo/generated.json in its test runs
# (it is gitignored), and tests expect the "dev" metadata in default.json.
export GOTOOLCHAIN=local GOPROXY=off GOSUMDB=off CGO_ENABLED=1
# Build the cgo parts (Wails GTK/WebKit glue) with the distribution flags.
export CGO_CFLAGS="%{optflags}" CGO_CXXFLAGS="%{optflags}" CGO_LDFLAGS="%{?build_ldflags}"
export GOFLAGS="-mod=vendor -buildvcs=false"
mv backend/buildinfo/generated.json generated.json.packaged
# Flaky, both race a background goroutine and fail when the removed cluster
# is still listed at the time of the check:
# - TestRemovingStartupSelection...: the startup connect goroutine
# - TestApplyClusterWorkspaceKeeps...: acceptWorkspaceSelection returns before
#   finishKubeconfigSelection has removed the cluster clients
go test -skip '^(TestRemovingStartupSelectionCancelsBuildAndRejectsItsLateClient|TestApplyClusterWorkspaceKeepsClusterUntilEveryWindowClosesItsTab)$' \
    ./backend/... ./internal/...
mv generated.json.packaged backend/buildinfo/generated.json
pushd frontend
# Flaky: measures the right dock width right after mounting and sometimes sees
# the 450px default instead of the 620px restored width.
sed -i "s/^  it('resizes an object panel already docked on the right to an edited default width'/  it.skip('resizes an object panel already docked on the right to an edited default width'/" \
    src/ui/settings/sections/ObjectPanelSection.test.tsx
grep -q "it.skip('resizes an object panel already docked" src/ui/settings/sections/ObjectPanelSection.test.tsx
# Busy OBS workers (seen on aarch64) can exceed vitest's default 5 s
# per-test timeout, so allow more time.
# The excluded files test upstream's lint tooling, not the application: they
# run Biome or import the native TypeScript 7 API, both left out by Source98.
npm test -- \
    --testTimeout=30000 \
    --exclude scripts/biome-complexity.test.mjs \
    --exclude scripts/check-biome-boundaries.test.mjs \
    --exclude scripts/check-error-reporting-boundaries.test.mjs
popd

%files
%license LICENSE
%doc README.md PRIVACY.md
%{_bindir}/%{name}
%{_datadir}/%{name}/
%{_datadir}/applications/%{name}.desktop
%{_datadir}/icons/hicolor/*/apps/%{name}.png
%{_datadir}/metainfo/%{appstream_id}.metainfo.xml

%changelog
