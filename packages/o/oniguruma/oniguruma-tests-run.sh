#!/bin/sh
# Run the installed Oniguruma upstream test programs.
# Each program runs its own set of cases against the installed libonig.

set -u

here=$(cd "$(dirname "$0")" && pwd)
bindir="$here/bin"

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT INT TERM
cd "$work" || exit 1

pass=0
fail=0
skip=0
cases=0

for t in "$bindir"/test*; do
    [ -x "$t" ] || continue
    name=$(basename "$t")
    log="$work/$name.log"
    if LC_ALL=C.UTF-8 "$t" >"$log" 2>&1; then
        pass=$((pass + 1))
        printf 'ok %s\n' "$name"
    else
        fail=$((fail + 1))
        printf 'FAIL %s\n' "$name"
        sed 's/^/    /' "$log"
    fi
    if [ -n "$(sed -n '/Ignore kofu-utf8.txt/p' "$log")" ]; then
        skip=$((skip + 1))
        printf 'skip %s:kofu-utf8.txt (data file not shipped, download only)\n' "$name"
    fi
    for n in $(sed -n 's/^RESULT *SUCC: *\([0-9][0-9]*\).*/\1/p' "$log"); do
        cases=$((cases + n))
    done
done

printf 'SUMMARY: pass=%d fail=%d skip=%d cases=%d\n' \
    "$pass" "$fail" "$skip" "$cases"

[ "$pass" -gt 0 ] || exit 1
[ "$fail" -eq 0 ]
