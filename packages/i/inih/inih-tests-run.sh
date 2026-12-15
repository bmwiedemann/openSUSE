#!/bin/sh
#
# Run the upstream inih test suite against the installed test binaries.
# Each test writes its result to stdout; runtest.sh compares it with the
# reference output shipped by upstream. Run it with:
#   /usr/libexec/inih-tests/run

set -u

here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/inih-tests.XXXXXX") || exit 1
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

# The tests read their .ini files from the current directory, so run from
# a writable copy instead of the read-only install tree.
mkdir -p "$tmp/root"
cp -a "$here/." "$tmp/root/" || {
    echo "cannot copy the test tree" >&2
    exit 1
}
cd "$tmp/root" || exit 1

pass=0
fail=0
skip=0

while read -r base exe; do
    [ -n "$base" ] || continue
    name=${exe##*/}
    log="$tmp/$name.log"
    if sh "$tmp/root/runtest.sh" "$tmp/root/$base" "$tmp/root/$exe" >"$log" 2>&1; then
        pass=$((pass + 1))
    else
        fail=$((fail + 1))
        echo "FAIL $name"
        while IFS= read -r line; do
            echo "    $line"
        done < "$log"
    fi
done < "$here/tests.list"

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"

if [ "$fail" -ne 0 ] || [ "$pass" -eq 0 ]; then
    exit 1
fi
exit 0
