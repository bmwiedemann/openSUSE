#!/bin/sh
# Run the upstream gc test programs against the installed libraries.
set -u

here=$(cd "$(dirname "$0")" && pwd)
libdir=@LIBDIR@
list="$here/tests.list"

tmp=$(mktemp -d) || exit 1
trap 'rm -rf "$tmp"' EXIT
cd "$tmp" || exit 1

export LD_LIBRARY_PATH="$libdir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LC_ALL=C

if [ ! -r "$list" ]; then
	echo "FAIL no test list at $list"
	exit 1
fi

pass=0
fail=0
skip=0

while IFS= read -r t; do
	[ -n "$t" ] || continue
	bin="$here/bin/$t"
	if [ ! -x "$bin" ]; then
		echo "FAIL $t (not installed)"
		fail=$((fail + 1))
		continue
	fi
	timeout 900 "$bin" >"$tmp/$t.log" 2>&1
	rc=$?
	if [ "$rc" -eq 0 ]; then
		echo "PASS $t"
		pass=$((pass + 1))
	else
		if [ "$rc" -eq 124 ]; then
			reason="timeout after 900s"
		else
			reason="exit $rc"
		fi
		echo "FAIL $t ($reason)"
		while IFS= read -r line; do
			printf '    %s\n' "$line"
		done <"$tmp/$t.log"
		fail=$((fail + 1))
	fi
done < "$list"

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
