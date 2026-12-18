#!/bin/sh
# Run the installed gst-check testsuite for GStreamer Editing Services.
set -u

here=$(cd "$(dirname "$0")" && pwd)
base=${TMPDIR:-/var/tmp}
tmp=$(mktemp -d "$base/gstreamer-editing-services-tests.XXXXXX") || exit 1
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cd "$tmp" || exit 1

if locale -a 2>/dev/null | grep -qiE '^C\.utf-?8$'; then
  export LC_ALL=C.UTF-8
else
  export LC_ALL=C
fi
unset GST_PLUGIN_PATH GST_PLUGIN_PATH_1_0
unset GST_PLUGIN_SYSTEM_PATH GST_PLUGIN_SYSTEM_PATH_1_0
export GST_REGISTRY="$tmp/registry.bin"
export GST_STATE_IGNORE_ELEMENTS=""
export CK_DEFAULT_TIMEOUT=30
export GES_TEST_FILES_PATH="$here/data/assets"
export HOME="$tmp"
export XDG_RUNTIME_DIR="$tmp/xdg"
export XDG_CACHE_HOME="$tmp/cache"
mkdir -p "$XDG_RUNTIME_DIR" "$XDG_CACHE_HOME"
chmod 700 "$XDG_RUNTIME_DIR"

expected="ges_asset ges_backgroundsource ges_basic ges_clip ges_effects \
ges_group ges_layer ges_markerlist ges_mixers ges_negative ges_overlays \
ges_project ges_tempochange ges_timelineedition ges_titles ges_track \
ges_transition ges_uriclip gescpp_cc nle_complex nle_nlecomposition \
nle_nleoperation nle_simple nle_tempochange"
missing=0
for t in $expected; do
  if [ ! -x "$here/bin/$t" ]; then
    echo "missing expected test: $here/bin/$t" >&2
    missing=$((missing + 1))
  fi
done
[ "$missing" -eq 0 ] || {
  echo "SUMMARY: pass=0 fail=1 skip=0"
  exit 1
}

pass=0
fail=0
skip=0

for t in "$here"/bin/*; do
  [ -x "$t" ] || continue
  name=${t##*/}
  log="$tmp/$name.log"
  if timeout 180 "$t" >"$log" 2>&1; then
    echo "PASS $name"
    pass=$((pass + 1))
  else
    rc=$?
    echo "FAIL $name (exit $rc)"
    sed 's/^/    /' "$log"
    fail=$((fail + 1))
  fi
done

echo "SUMMARY: pass=$pass fail=$fail skip=$skip"
[ "$fail" -eq 0 ] && [ "$pass" -gt 0 ]
