#!/bin/sh
# Run the upstream libcpuid CPU-database test suite against the
# installed cpuid_tool. Every *.test / *.test.xz file under the
# installed data directory is one test case.
set -u

here=$(cd "$(dirname "$0")" && pwd)
tool="@CPUID_TOOL@"
testdir="@TESTS_DATADIR@"

if [ ! -x "$tool" ]; then
	echo "cpuid_tool not found at $tool" >&2
	echo "SUMMARY: pass=0 fail=0 skip=0"
	exit 1
fi
if [ ! -d "$testdir" ]; then
	echo "test data directory not found at $testdir" >&2
	echo "SUMMARY: pass=0 fail=0 skip=0"
	exit 1
fi

work=$(mktemp -d "${TMPDIR:-/var/tmp}/libcpuid-tests.XXXXXX") || exit 1
trap 'rm -rf "$work"' EXIT
cd "$work" || exit 1

LC_ALL=C
export LC_ALL

python3 "$here/run_tests.py" "$tool" "$testdir" > "$work/run.log" 2>&1
rc=$?

total=$(grep -c '^Test \[' "$work/run.log")
pass=$(grep -c ']: OK$' "$work/run.log")
fail=$((total - pass))

if [ "$fail" -gt 0 ]; then
	echo "Failing tests:"
	grep -v ']: OK$' "$work/run.log" | sed 's/^/  /'
fi
if [ "$rc" -ne 0 ] && [ "$fail" -eq 0 ]; then
	echo "run_tests.py exited $rc without a per-test result:"
	sed 's/^/  /' "$work/run.log"
	fail=1
fi

echo "SUMMARY: pass=$pass fail=$fail skip=0"
[ "$pass" -gt 0 ] && [ "$fail" -eq 0 ]
