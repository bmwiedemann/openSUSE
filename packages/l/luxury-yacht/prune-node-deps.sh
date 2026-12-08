#!/bin/sh
# Regenerate the trimmed frontend package.json and package-lock.json from the
# upstream source tarball, then rerun the node_modules service:
#
#   ./prune-node-deps.sh && osc service manualrun
#
# Upstream's lockfile carries lint, typecheck and Storybook tools that the
# package build does not run, plus prebuilt binaries for every platform
# (~940 MB of npm tarballs). This script
#   1. removes the devDependencies listed below with npm, so their
#      transitive dependencies leave the lockfile too, and
#   2. drops lockfile entries whose os/cpu/libc restrictions exclude
#      Linux glibc on x86_64 and aarch64; npm would skip them anyway.
# Needs network access, npm and python3. Run it in the package directory.
set -eu

# Not used by `vite build` or `vitest run`.
UNUSED_DEV_DEPS="@biomejs/biome @storybook/react @storybook/react-vite
storybook react-docgen knip typescript @vitest/coverage-v8"

name=luxury-yacht
version=$(sed -n 's/^Version:[[:space:]]*//p' "$name.spec")
pkgdir=$PWD
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT

tar -xzf "$name-$version.tar.gz" -C "$tmp" \
    "app-$version/frontend/package.json" \
    "app-$version/frontend/package-lock.json" \
    "app-$version/frontend/.npmrc"
cd "$tmp/app-$version/frontend"

# shellcheck disable=SC2086
npm uninstall --package-lock-only --ignore-scripts --no-audit --no-fund \
    $UNUSED_DEV_DEPS

python3 -I - package-lock.json <<'EOF'
import json, sys

path = sys.argv[1]
with open(path) as f:
    lock = json.load(f)

def allowed(values, wanted):
    if not values:
        return True
    if any(v.startswith("!") for v in values):
        return not any(v[1:] in wanted for v in values if v.startswith("!"))
    return any(v in wanted for v in values)

packages = lock["packages"]
for key in [k for k in packages if k]:
    meta = packages[key]
    if not (allowed(meta.get("os"), {"linux"})
            and allowed(meta.get("cpu"), {"x64", "arm64"})
            and allowed(meta.get("libc"), {"glibc"})):
        del packages[key]

with open(path, "w") as f:
    json.dump(lock, f, indent=2)
    f.write("\n")
EOF

cp package.json "$pkgdir/package.json"
cp package-lock.json "$pkgdir/package-lock.json"
