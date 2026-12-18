#!/bin/bash
# Run the Luanti functional integration testsuite (devtest game) against
# the installed binaries. Prints a final SUMMARY line with pass/fail/skip.
set -u

bindir="@BINDIR@"
here=$(cd "$(dirname "$0")" && pwd)

work=$(mktemp -d "${TMPDIR:-/var/tmp}/luanti-tests.XXXXXXXX") || {
	echo "cannot create a work directory" >&2
	exit 1
}
trap 'rm -rf "$work"' EXIT

# The upstream test_multiplayer.sh expects <root>/bin/luanti, its helper
# mod below <root>/util and writes its world and logs below <root>/tests.
mkdir -p "$work/bin" "$work/util" "$work/games"
ln -s "$bindir/luanti" "$work/bin/luanti"
cp -a "$here/helper_mod" "$work/util/helper_mod"
cp -a "$here/games/devtest" "$work/games/devtest"
cp "$here/test_multiplayer.sh" "$work/util/test_multiplayer.sh"
chmod 0755 "$work/util/test_multiplayer.sh"

export LUANTI_GAME_PATH="$work/games"
export LUANTI_USER_PATH="$work/userdata"
export ALSOFT_DRIVERS=null
mkdir -p "$LUANTI_USER_PATH"

runlog="$work/run.log"
suite_timeout="${LUANTI_TEST_TIMEOUT:-240}"
timeout --signal=TERM --kill-after=30 "$suite_timeout" \
	"$work/util/test_multiplayer.sh" >"$runlog" 2>&1
rc=$?

resultlog="$work/tests/log.txt"
pass=0
fail=0
if [ -f "$resultlog" ]; then
	pass=$(grep -c '\[PASS\]' "$resultlog")
	fail=$(grep -c '\[FAIL\]' "$resultlog")
fi

if [ "$rc" -ne 0 ] && [ "$fail" -eq 0 ]; then
	echo "FAIL integration (test_multiplayer.sh exited $rc)"
	fail=$((fail + 1))
fi
if [ ! -f "$resultlog" ]; then
	echo "FAIL integration (no server and client log was produced)"
	if [ "$fail" -eq 0 ]; then
		fail=1
	fi
fi

if [ "$fail" -gt 0 ]; then
	if [ -f "$resultlog" ]; then
		echo "---- server and client log ----"
		tail -n 200 "$resultlog" | sed 's/^/    /'
	else
		echo "---- test harness log ----"
		tail -n 200 "$runlog" | sed 's/^/    /'
	fi
elif [ -f "$resultlog" ]; then
	grep -E 'Devtest Unit Test Results:|failed tests\.' "$resultlog" | tail -n 2
fi

echo "SUMMARY: pass=$pass fail=$fail skip=0"
if [ "$fail" -gt 0 ] || [ "$pass" -eq 0 ]; then
	exit 1
fi
exit 0
