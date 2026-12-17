#!/bin/sh
# Run the SDL3_mixer upstream test programs against the installed library.
set -u

here=$(cd "$(dirname "$0")" && pwd)
bindir="$here/bin"
data="$here/splash.wav"

# The tests open an audio and (for testmixer) a video device. Use the SDL
# dummy drivers so the run needs no hardware.
export SDL_AUDIODRIVER=dummy
export SDL_VIDEODRIVER=dummy

pass=0
fail=0
skip=0

work=$(mktemp -d "${TMPDIR:-/var/tmp}/SDL3_mixer-tests.XXXXXX") || exit 1
trap 'rm -rf "$work"' EXIT

if [ ! -r "$data" ]; then
    echo "missing test data: $data" >&2
    echo "SUMMARY: pass=0 fail=0 skip=0"
    exit 1
fi

run_test() {
    name=$1
    if [ ! -x "$bindir/$name" ]; then
        echo "FAIL $name (binary missing)"
        fail=$((fail + 1))
        return
    fi
    log="$work/$name.log"
    timeout 60 "$bindir/$name" "$data" >"$log" 2>&1
    rc=$?
    if [ "$rc" -eq 0 ]; then
        pass=$((pass + 1))
        echo "PASS $name"
    else
        fail=$((fail + 1))
        echo "FAIL $name (rc=$rc)"
        cat "$log"
    fi
}

run_test testaudiodecoder
run_test testmixer

echo "skip testspatialization (interactive window demo, runs until QUIT/ESC)"
skip=$((skip + 1))

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
if [ "$fail" -gt 0 ] || [ "$pass" -eq 0 ]; then
    exit 1
fi
exit 0
