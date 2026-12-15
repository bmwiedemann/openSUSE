#!/bin/sh
#
# Run the upstream libbsd testsuite against the installed library.
#
set -u

here=$(cd "$(dirname "$0")" && pwd)
libdir='@LIBDIR@'

export LD_LIBRARY_PATH="$libdir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
export LC_ALL=C.UTF-8

work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT INT TERM

pass=0
fail=0
skip=0

run_test() {
	name=$1
	log="$work/$name.log"

	if timeout 120 "$here/bin/$name" >"$log" 2>&1; then
		pass=$((pass + 1))
		echo "PASS $name"
		return
	fi

	rc=$?
	if [ "$rc" -eq 124 ]; then
		echo "FAIL $name (timeout after 120s)"
	else
		echo "FAIL $name (exit $rc)"
	fi
	fail=$((fail + 1))
	while IFS= read -r line; do
		printf '    %s\n' "$line"
	done <"$log"
}

skip_test() {
	echo "skip $1 ($2)"
	skip=$((skip + 1))
}

# These two only compile the source headers with the build compiler and the
# config.h generated at build time; they are covered by %check and are not
# functional tests of the installed library.
skip_test headers-overlay "needs a C compiler and the build-tree source headers"
skip_test headers-system "needs a C compiler and the build-tree source headers"
# nlist(3) reads the .symtab of its own executable; the RPM build moves the
# symbol table to libbsd-tests-debuginfo, so the test cannot run stripped.
skip_test nlist "reads its own ELF symbol table, removed by the RPM strip"

for t in overlay bzero closefrom endian explicit_bzero humanize fgetln \
	funopen fparseln fpurge md5 proctitle-init progname pwcache \
	setmode strl strmode strnstr strtonum vis vis-openbsd; do
	if [ -x "$here/bin/$t" ]; then
		run_test "$t"
	else
		echo "FAIL $t (missing binary)"
		fail=$((fail + 1))
	fi
done

# Built only when the compiler supports GNU init arrays (libbsd-ctor).
if [ -x "$here/bin/proctitle" ]; then
	run_test proctitle
else
	skip_test proctitle "libbsd-ctor not built on this architecture"
fi

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"

[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
