#!/bin/sh
# Run the upstream nbd functional tests against the installed nbd tools.
# The tests use the NBD protocol over a loopback socket; no kernel nbd
# device is needed for the bulk of them.
set -u

here=$(cd "$(dirname "$0")" && pwd)
work=$(mktemp -d) || exit 1
trap 'rm -rf "$work"' EXIT HUP INT TERM
export TMPDIR="$work"
LC_ALL=C.UTF-8
export LC_ALL

list="$here/tests.list"
if [ ! -f "$list" ]; then
	echo "missing test list: $list" >&2
	exit 1
fi

cd "$here/tests" || exit 1
logs="$work/logs"
mkdir -p "$logs"

pass=0
fail=0
skip=0

for name in $(cat "$list"); do
	case "$name" in
	inetd)
		echo "skip $name (inetd mode needs syslog support, not enabled in this build)"
		skip=$((skip + 1))
		continue
		;;
	esac

	log="$logs/$name.log"
	if sh ./simple_test "./$name" >"$log" 2>&1; then
		echo "PASS $name"
		pass=$((pass + 1))
	else
		echo "FAIL $name"
		while IFS= read -r line; do
			echo "    $line"
		done <"$log"
		fail=$((fail + 1))
	fi
done

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
