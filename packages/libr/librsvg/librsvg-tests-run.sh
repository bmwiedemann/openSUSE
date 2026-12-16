#!/bin/sh
# Run the upstream librsvg C API tests against the installed library.
#
# The upstream test binary locates its fixtures through
# g_test_build_filename (G_TEST_DIST, "../../rsvg/tests/fixtures").  That
# path is not compiled in, so point G_TEST_SRCDIR at a private tree with
# the matching layout instead of shipping it under /usr/lib/rsvg.  The
# fixtures are copied so the read-only install tree is never written.
set -u

here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

mkdir -p "$tmp/src/rsvg/tests" "$tmp/src/a/b"
cp -a "$here/data" "$tmp/src/rsvg/tests/fixtures"
export G_TEST_SRCDIR="$tmp/src/a/b"
export G_TEST_BUILDDIR="$tmp/src/a/b"
export LC_ALL=C.UTF-8

log="$tmp/api.log"
"$here/bin/api" --tap -k >"$log" 2>&1
rc=$?

pass=0
fail=0
skip=0
while IFS= read -r line; do
    case "$line" in
        'ok '*)
            case "$line" in
                *'# SKIP'*) skip=$((skip + 1)) ;;
                *) pass=$((pass + 1)) ;;
            esac
            ;;
        'not ok '*) fail=$((fail + 1)) ;;
    esac
done <"$log"

# A crashed or aborted run must never look green.
if [ "$fail" -eq 0 ] && [ "$rc" -ne 0 ]; then
    fail=1
fi

if [ "$skip" -gt 0 ]; then
    grep '# SKIP' "$log" | while IFS= read -r line; do
        echo "skip ${line#*\# SKIP}"
    done
fi

if [ "$fail" -gt 0 ] || [ "$rc" -ne 0 ]; then
    echo "FAIL librsvg-c-api (exit $rc)"
    sed 's/^/    /' "$log"
fi

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"

[ "$fail" -eq 0 ] || exit 1
[ "$pass" -gt 0 ] || {
    echo "no tests ran" >&2
    exit 1
}
exit 0
