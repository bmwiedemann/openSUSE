#!/bin/sh -e
# Regenerate the package from upstream git main and submit it to openSUSE:Factory.
# Only the "manual" services run here: obs_scm extracts dist/rpm/retry.spec and
# generates the obscpio, changes and obsinfo; set_version bumps the spec Version.
# The tar and recompress services stay "buildtime", so no tarball is committed.
cd "$(dirname "$0")"

osc up
for obscpio in *.obscpio; do
	[ -e "$obscpio" ] || continue
	osc rm "$obscpio"
done
osc service manualrun

version=$(sed -n 's/^version: //p' retry.obsinfo)
grep -qx "Version: *$version" retry.spec ||
	{
		echo "retry.spec does not carry version $version" >&2
		exit 1
	}

osc add retry-*.obscpio _servicedata
osc ci -m "Update to $version"
osc sr -m "Update to $version"
