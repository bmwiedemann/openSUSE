#!/bin/sh
# Run the upstream re2c test suite against the installed re2c.
set -u

here=$(cd "$(dirname "$0")" && pwd)

work=$(mktemp -d "${TMPDIR:-/tmp}/re2c-tests.XXXXXX") || {
    echo "cannot create a temporary directory" >&2
    exit 1
}
trap 'rm -rf "$work"' EXIT HUP INT TERM

cd "$work" || exit 1
log="$work/run.log"

LC_ALL=C.UTF-8
export LC_ALL

python3 "$here/data/run_tests.py" "$@" >"$log" 2>&1
rc=$?

all=$(sed -n 's/^All:[[:space:]]*//p' "$log" | tail -n 1)
ran=$(sed -n 's/^Ran:[[:space:]]*//p' "$log" | tail -n 1)
pass=$(sed -n 's/^Passed:[[:space:]]*//p' "$log" | tail -n 1)
hard=$(sed -n 's/^Hard errors:[[:space:]]*//p' "$log" | tail -n 1)

case "$all" in '' | *[!0-9]*) all=0 ;; esac
case "$ran" in '' | *[!0-9]*) ran=0 ;; esac
case "$pass" in '' | *[!0-9]*) pass=0 ;; esac
case "$hard" in '' | *[!0-9]*) hard=0 ;; esac

skip=$((all - ran))
fail=$hard

if [ "$rc" -ne 0 ] || [ "$fail" -ne 0 ] || [ "$pass" -eq 0 ]; then
    [ "$fail" -ne 0 ] || fail=1
    echo "re2c test suite failed (exit $rc):"
    sed 's/^/    /' "$log"
fi

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
[ "$rc" -eq 0 ] && [ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
