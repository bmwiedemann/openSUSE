#!/bin/sh
# Run the brotli upstream functional tests against the installed CLI.
#
# The roundtrip cases mirror the ctest entries that the upstream
# CMakeLists.txt registers through tests/run-roundtrip-test.cmake. The
# compatibility cases mirror tests/run-compatibility-test.cmake. The
# build-time ctest configuration only registers the roundtrip cases (its
# relative-path EXISTS check does not find the reference files), so the
# compatibility cases run here and not in %check.
set -u

here=$(cd "$(dirname "$0")" && pwd) || exit 1
data=$here/data
brotli=@BROTLI@

work=$(mktemp -d "${TMPDIR:-/var/tmp}/brotli-tests.XXXXXX") || exit 1
trap 'rm -rf "$work"' EXIT HUP INT TERM

pass=0
fail=0
skip=0

report_fail() {
    fail=$((fail + 1))
    echo "FAIL $1"
    sed 's/^/    /' "$2"
}

roundtrip() {
    name=$1
    input=$2
    quality=$3
    out=$work/$name.q$quality
    log=$work/$name.q$quality.log
    if (
        set -e
        "$brotli" --force --quality="$quality" "$input" --output="$out.br"
        "$brotli" --force --decompress "$out.br" --output="$out.unbr"
        cmp "$input" "$out.unbr"
    ) >"$log" 2>&1; then
        pass=$((pass + 1))
    else
        report_fail "$name/q$quality" "$log"
    fi
}

compat() {
    name=$1
    input=$2
    reference=$3
    out=$work/$name.unbr
    log=$work/$name.compat.log
    if (
        set -e
        "$brotli" --force --decompress "$input" --output="$out"
        cmp "$reference" "$out"
    ) >"$log" 2>&1; then
        pass=$((pass + 1))
    else
        report_fail "compat/$name" "$log"
    fi
}

for spec in encode:encode.c.txt dictionary:dictionary.h.txt decode:decode.c.txt; do
    name=${spec%%:*}
    file=${spec#*:}
    for quality in 1 6 9 11; do
        roundtrip "$name" "$data/$file" "$quality"
    done
done

# The compatibility reference for the empty stream is an empty file.
: > "$work/empty.reference"
compat empty "$data/empty.compressed" "$work/empty.reference"
compat ukkonooa "$data/ukkonooa.compressed" "$data/ukkonooa"

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
