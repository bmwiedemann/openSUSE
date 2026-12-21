#!/bin/bash
# Generate vendor.tar.zst (Source1 of clavix.spec): the vendored crates.
#
# The web UI is not built here nor on OBS. Source2 of the spec is the
# clavix-X.Y.Z-frontend.tar.gz that upstream's release workflow builds from the
# tag and attests, so the package needs neither Node.js nor npm packages. This
# script checks that attestation.
#
# Update workflow (the _service builds from an upstream release tag):
#   1. bump the revision (vX.Y.Z) in _service
#   2. remove the old obscpio and frontend tarball, run `osc service manualrun`
#      - obs_scm fetches the tag, set_version writes Version in clavix.spec,
#        download_files fetches the frontend tarball
#   3. ./prepare-vendor.sh
#      - verifies the frontend tarball, then vendors the crates
#   4. osc addremove, osc commit
#
# Needs network and: gh (logged in), cargo, cargo-vendor-filterer, cpio, jq,
# patch, rpmspec, tar, zstd
#
# Usage: ./prepare-vendor.sh [--keep]
#   --keep      keep the work directory

set -euo pipefail

KEEP=0
for arg; do
	case $arg in
		--keep) KEEP=1 ;;
		*) echo "unknown argument: $arg" >&2; exit 1 ;;
	esac
done

PKGDIR=$(cd "$(dirname "$0")" && pwd)
SPEC=$PKGDIR/clavix.spec
VERSION=$(sed -n 's/^Version:\s*//p' "$SPEC")
MTIME=$(sed -n 's/^mtime:\s*//p' "$PKGDIR/clavix.obsinfo")
COMMIT=$(sed -n 's/^commit:\s*//p' "$PKGDIR/clavix.obsinfo")
OBSCPIO=$PKGDIR/clavix-$VERSION.obscpio
FRONTEND=$PKGDIR/clavix-$VERSION-frontend.tar.gz

die() { echo "ERROR: $*" >&2; exit 1; }

[ -f "$OBSCPIO" ] || die "$OBSCPIO not found, run 'osc service manualrun' first"
[ -f "$FRONTEND" ] || die "$FRONTEND not found, run 'osc service manualrun' first"
[ -n "$COMMIT" ] || die "no commit in clavix.obsinfo"

# Same check as in upstream's README: signed by the release workflow, from the
# tag. The source digest ties the tarball to the commit obs_scm checked out.
echo ">>> Verifying $(basename "$FRONTEND")"
gh attestation verify "$FRONTEND" --repo clavix-org/clavix \
	--signer-workflow clavix-org/clavix/.github/workflows/release.yml \
	--source-ref "refs/tags/v$VERSION" --source-digest "$COMMIT" \
	|| die "attestation of $(basename "$FRONTEND") does not verify"
echo "    sha256: $(sha256sum "$FRONTEND" | cut -d' ' -f1)"
outside=$(tar -tzf "$FRONTEND" | { grep -vE '^build(/|$)' || true; })
[ -z "$outside" ] || die "$(basename "$FRONTEND") has files outside build/: $outside"

WORKDIR=$(mktemp -d -t clavix-vendor.XXXXXX)
cleanup() {
	local rc=$?
	if [ $KEEP = 1 ] || [ $rc != 0 ]; then
		echo ">>> Work directory kept: $WORKDIR"
	else
		rm -rf "$WORKDIR"
	fi
}
trap cleanup EXIT

echo ">>> Extracting $(basename "$OBSCPIO")"
(cd "$WORKDIR" && cpio -idm --quiet < "$OBSCPIO")
cd "$WORKDIR/clavix-$VERSION"

# Keep dependency resolution on the same sources as %autosetup, including
# downstream patches that add Rust dependencies.
echo ">>> Applying package patches"
rpmspec -P "$SPEC" | sed -n 's/^Patch[0-9]*:[[:space:]]*//p' |
while IFS= read -r patch_file; do
	patch --batch --fuzz=0 -p1 -i "$PKGDIR/$patch_file"
done

echo ">>> Vendoring crates"
pushd src-tauri >/dev/null
[ -e .cargo/config.toml ] && die "src-tauri/.cargo/config.toml exists upstream now, append to it"
cargo vendor-filterer --platform='*-unknown-linux-gnu' --all-features > "$WORKDIR/config.toml"
mv "$WORKDIR/config.toml" .cargo/config.toml

echo ">>> Removing prebuilt binaries"
find vendor -type f \( -name '*.exe' -o -name '*.dll' -o -name '*.dylib' -o -name '*.lib' \
	-o -name '*.so' -o -name '*.so.*' -o -name '*.o' -o -name '*.a' \) -print -delete

echo ">>> Clearing crate file checksums"
# files were removed from the vendored crates
# https://blogs.gnome.org/mcatanzaro/2020/05/18/patching-vendored-rust-dependencies/
for f in vendor/*/.cargo-checksum.json; do
	jq -c '.files={}' "$f" > "$f.new" && mv "$f.new" "$f"
done
find vendor -type d -empty -delete
popd >/dev/null

echo ">>> Creating vendor.tar.zst"
tar --sort=name --owner=0 --group=0 --numeric-owner --mtime="@$MTIME" -cf - \
	src-tauri/.cargo/config.toml src-tauri/vendor \
	| zstd -19 -T0 -q -o "$WORKDIR/vendor.tar.zst"
mv "$WORKDIR/vendor.tar.zst" "$PKGDIR/vendor.tar.zst"
echo ">>> Done: $(du -h "$PKGDIR/vendor.tar.zst" | cut -f1) $PKGDIR/vendor.tar.zst"
