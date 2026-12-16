#!/bin/sh
#
# Run the upstream dbus-broker functional tests against the installed
# broker. Prints a single SUMMARY line and exits non-zero on failure.
#
set -u

here=$(cd "$(dirname "$0")" && pwd)
bindir=@BINDIR@

tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

export LC_ALL=C.UTF-8
export DBUS_BROKER_TEST_BROKER="$bindir/dbus-broker"
unset DBUS_BROKER_TEST_DAEMON

pass=0
fail=0
skip=0

for t in test-broker test-driver test-fdstream test-lifetime test-matches; do
    log="$tmp/$t.log"
    if timeout 300 "$here/dbus/$t" >"$log" 2>&1; then
        pass=$((pass + 1))
    else
        rc=$?
        if [ "$rc" -eq 124 ]; then
            echo "FAIL $t (timeout)"
        else
            echo "FAIL $t (exit $rc)"
        fi
        sed 's/^/    /' "$log"
        fail=$((fail + 1))
    fi
done

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
