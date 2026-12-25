#!/bin/sh
# Wrapper around one installed IBus test program. It starts a private
# D-Bus session and an ibus-daemon when none runs, then executes the
# test from the same directory. Tests that need a display print a TAP
# skip and exit 0 when neither DISPLAY nor WAYLAND_DISPLAY is set.

set -u

here=$(cd "$(dirname "$0")" && pwd)
name=${1:-}
data=${2:-}
if [ $# -ge 2 ]; then
    shift 2
elif [ $# -eq 1 ]; then
    shift
fi

if [ -z "$name" ]; then
    echo "usage: $0 TEST [DATADIR] [ARGS...]" >&2
    exit 2
fi
test_program="$here/$name"
if [ ! -x "$test_program" ]; then
    echo "test program not found: $test_program" >&2
    exit 1
fi

needs_display=0
case $name in
ibus-compose*|xkb-latin-layouts)
    needs_display=1
    ;;
esac
if [ "$needs_display" = 1 ] && [ -z "${DISPLAY:-}" ] && \
   [ -z "${WAYLAND_DISPLAY:-}" ]; then
    printf '1..0 # SKIP no display available\n'
    exit 0
fi

# The only ibus-share test compares the local machine-id with the one
# D-Bus reports. Skip it when the system has no usable machine-id.
if [ "$name" = ibus-share ]; then
    machine_id=
    for f in /etc/machine-id /var/lib/dbus/machine-id; do
        if [ -r "$f" ]; then
            machine_id=$(cat "$f" 2>/dev/null) && [ -n "$machine_id" ] && break
        fi
    done
    if [ -z "$machine_id" ]; then
        printf '1..0 # SKIP no valid D-Bus machine-id\n'
        exit 0
    fi
fi

# Set HOME before starting the session bus so the dconf service and the
# tests share one dconf database.
if [ -n "${IBUS_TESTS_TMP:-}" ]; then
    tmp=$IBUS_TESTS_TMP
else
    tmp=$(mktemp -d) || exit 1
    export IBUS_TESTS_TMP="$tmp"
fi
export HOME="$tmp/home"
export XDG_CONFIG_HOME="$HOME/.config"
export XDG_CACHE_HOME="$HOME/.cache"
export XDG_DATA_HOME="$HOME/.local/share"
mkdir -p "$XDG_CONFIG_HOME" "$XDG_CACHE_HOME" "$XDG_DATA_HOME"
cd "$tmp" || exit 1
log="$tmp/test.log"

if [ -z "${DBUS_SESSION_BUS_ADDRESS:-}" ] && \
   [ "${IBUS_TESTS_BUS:-0}" != 1 ]; then
    if ! command -v dbus-run-session >/dev/null 2>&1; then
        echo "dbus-run-session not found" >&2
        exit 1
    fi
    IBUS_TESTS_BUS=1 exec dbus-run-session -- "$0" "$name" "$data" "$@"
fi

wm_pid=
ibus_pid=
cleanup() {
    if [ -n "$ibus_pid" ]; then
        ibus exit >/dev/null 2>&1 || kill "$ibus_pid" >/dev/null 2>&1
    fi
    if [ -n "$wm_pid" ]; then
        kill "$wm_pid" >/dev/null 2>&1
    fi
    if [ "$name" = xkb-latin-layouts ]; then
        setxkbmap -layout us >/dev/null 2>&1 || true
    fi
    rm -rf "$tmp"
}
trap cleanup EXIT HUP INT TERM

if command -v ibus-daemon >/dev/null 2>&1; then
    ibus-daemon --cache=none --panel=disable --emoji-extension=disable \
        --config=default --daemonize >/dev/null 2>&1 || true
    i=0
    while [ "$i" -lt 60 ]; do
        ibus list-engine >/dev/null 2>&1 && break
        i=$((i + 1))
        sleep 0.5
    done
fi

# ibus-compose needs a window manager for keyboard focus. Start a light
# one when none owns the display; without one, skip with a named reason.
if [ -n "${DISPLAY:-}" ]; then
    case $name in
    ibus-compose*)
        wm_running=0
        if command -v xprop >/dev/null 2>&1 && \
           xprop -root _NET_SUPPORTING_WM_CHECK 2>/dev/null | \
           grep -q 'window id #'; then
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
        ;;
    esac
fi

export GTK_IM_MODULE=ibus
export GTK_A11Y=none
timeout "${IBUS_TEST_TIMEOUT:-120}" "$test_program" "$data" "$@" >"$log" 2>&1
rc=$?
cat "$log"
if [ "$rc" -ne 0 ]; then
    echo "# $name exited with $rc" >&2
fi
exit "$rc"
