#!/bin/sh
# Run the installed libsearpc upstream test suite.
set -u

libdir="@LIBDIR@"
if [ -n "$libdir" ]; then
    LD_LIBRARY_PATH="$libdir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
    export LD_LIBRARY_PATH
fi

here=$(cd "$(dirname "$0")" && pwd)
bin="$here/bin/test-searpc"
list="$here/tests.list"

usage_fail() {
    echo "FAIL $1" >&2
    echo "SUMMARY: pass=0 fail=1 skip=0"
    exit 1
}

[ -x "$bin" ] || usage_fail "test-searpc (missing $bin)"
[ -s "$list" ] || usage_fail "test-searpc (missing $list)"

work=$(mktemp -d "${TMPDIR:-/var/tmp}/libsearpc-tests.XXXXXX") ||
    usage_fail "test-searpc (cannot create work dir)"
trap 'rm -rf "$work"' EXIT HUP INT TERM

out="$work/stdout"
err="$work/stderr"

(
    cd "$work" || exit 1
    "$bin"
) >"$out" 2>"$err"
rc=$?

status=$(sed -n '3p' "$out")

pass=0
fail=0
skip=0
rest=$status

while IFS= read -r name; do
    [ -n "$name" ] || continue
    ch=
    if [ -n "$rest" ]; then
        ch=${rest%"${rest#?}"}
        rest=${rest#?}
    fi
    case "$ch" in
        .) pass=$((pass + 1)) ;;
        S) skip=$((skip + 1)); echo "skip $name (clar skip)" ;;
        F) fail=$((fail + 1)); echo "FAIL $name" ;;
        *) fail=$((fail + 1)); echo "FAIL $name (no status reported)" ;;
    esac
done < "$list"

if [ -n "$rest" ]; then
    echo "FAIL test-searpc (unexpected extra status '$rest')"
    fail=$((fail + 1))
fi

if [ "$rc" -ne 0 ] && [ "$fail" -eq 0 ]; then
    echo "FAIL test-searpc (exit $rc)"
    fail=$((fail + 1))
fi

if [ "$fail" -gt 0 ] || [ "$rc" -ne 0 ]; then
    echo "--- test-searpc stdout ---"
    sed 's/^/  /' "$out"
    echo "--- test-searpc stderr ---"
    sed 's/^/  /' "$err"
fi

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"

[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
