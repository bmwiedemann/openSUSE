#!/bin/sh
# Wrapper around the installed ibus-hangul GUI test. It runs the test
# program from the same directory. The test needs an X display, a session
# bus, a running ibus-daemon and a window manager for keyboard focus.

set -u

here=$(cd "$(dirname "$0")" && pwd)
test_program="$here/ibus-hangul"

if [ -z "${DISPLAY:-}" ] && [ -z "${WAYLAND_DISPLAY:-}" ]; then
    printf '1..0 # SKIP no display available\n'
    exit 0
fi

if [ -z "${DBUS_SESSION_BUS_ADDRESS:-}" ] && [ "${IBUS_HANGUL_TESTS_BUS:-0}" != 1 ]; then
    if ! command -v dbus-run-session >/dev/null 2>&1; then
        echo "dbus-run-session not found" >&2
        exit 1
    fi
    IBUS_HANGUL_TESTS_BUS=1 exec dbus-run-session -- "$0" "$@"
fi

export GTK_IM_MODULE=ibus

wm_pid=
ibus_pid=
cleanup() {
    if [ -n "$wm_pid" ]; then
        kill "$wm_pid" >/dev/null 2>&1 || true
    fi
    if [ -n "$ibus_pid" ]; then
        ibus exit >/dev/null 2>&1 || true
        kill "$ibus_pid" >/dev/null 2>&1 || true
    fi
}
trap cleanup EXIT
trap 'exit 143' HUP INT TERM

if ! ibus list-engine >/dev/null 2>&1 && command -v ibus-daemon >/dev/null 2>&1; then
    ibus-daemon --xim --panel disable --config disable &
    ibus_pid=$!
    i=0
    while [ "$i" -lt 40 ]; do
        ibus list-engine >/dev/null 2>&1 && break
        i=$((i + 1))
        sleep 0.5
    done
fi

# The GTK window gets keyboard focus only when a window manager runs, and
# under xvfb-run there is none. Start a lightweight one; IceWM exits by
# itself when another window manager already owns the screen, so this is
# also safe inside a real desktop session.
if [ -n "${DISPLAY:-}" ]; then
    wm_running=0
    if command -v xprop >/dev/null 2>&1 && \
       xprop -root _NET_SUPPORTING_WM_CHECK 2>/dev/null | grep -q 'window id #'; then
        wm_running=1
    fi
    if [ "$wm_running" = 0 ]; then
        if command -v icewm >/dev/null 2>&1; then
            icewm >/dev/null 2>&1 &
            wm_pid=$!
            sleep 2
        else
            printf '1..0 # SKIP no window manager available\n'
            exit 0
        fi
    fi
fi

timeout 60 "$test_program" "$@"
