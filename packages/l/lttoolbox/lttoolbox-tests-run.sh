#!/bin/sh
# Run the upstream lttoolbox tests against the installed programs.
set -u
here=$(cd "$(dirname "$0")" && pwd)
bindir="@BINDIR@"
work=$(mktemp -d "${TMPDIR:-/var/tmp}/lttoolbox-tests.XXXXXX") || exit 1
trap 'rm -rf "$work"' EXIT INT TERM

cd "$here/tests" || exit 1
log="$work/output.log"
timeout 900 python3 "$here/tests/run_tests.py" "$bindir" >"$log" 2>&1
rc=$?

pass=0
fail=0
skip=0
while IFS= read -r line; do
	case $line in
	*"... ok") pass=$((pass + 1)) ;;
	*"... FAIL") fail=$((fail + 1)) ;;
	*"... ERROR") fail=$((fail + 1)) ;;
	*"... unexpected success") fail=$((fail + 1)) ;;
	*"... expected failure") pass=$((pass + 1)) ;;
	*"... skipped"*) skip=$((skip + 1)) ;;
	esac
done <"$log"

if [ "$rc" -ne 0 ] && [ "$fail" -eq 0 ]; then
	echo "test suite exited with status $rc" >&2
	fail=1
fi

printf 'lttoolbox tests against %s\n' "$bindir"
if [ "$fail" -gt 0 ] || [ "$rc" -ne 0 ]; then
	sed 's/^/  /' "$log"
fi
printf 'SUMMARY: pass=%d fail=%d skip=%d\n' "$pass" "$fail" "$skip"
[ "$fail" -eq 0 ] || exit 1
[ "$pass" -gt 0 ] || exit 1
exit 0
