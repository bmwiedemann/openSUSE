#!/bin/sh
# Run the installed gst-check testsuite for gstreamer-plugins-bad.
set -u

here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/gstreamer-plugins-bad-tests.XXXXXX") || exit 1
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cd "$tmp" || exit 1

export LC_ALL=C.UTF-8
unset GST_PLUGIN_PATH GST_PLUGIN_PATH_1_0
unset GST_PLUGIN_SYSTEM_PATH GST_PLUGIN_SYSTEM_PATH_1_0
export LD_LIBRARY_PATH="$here/lib"
export GST_REGISTRY="$tmp/registry.bin"
export GST_STATE_IGNORE_ELEMENTS=
export CK_DEFAULT_TIMEOUT=20

pass=0
fail=0
skip=0

for t in "$here"/bin/*; do
  [ -x "$t" ] || continue
  name=${t##*/}
  case "$name" in
    elements_dashsink)
      echo "skip $name (openh264 encoder unavailable: openSUSE ships the noopenh264 stub)"
      skip=$((skip + 1))
      continue
      ;;
    elements_fdkaac)
      echo "skip $name (libfdk-aac in openSUSE lacks the HE-AAC profile the test uses)"
      skip=$((skip + 1))
      continue
      ;;
    *_cudaconvert|*_cudafilter|*_cudamemory|*_nvenc|*_nvdec|\
    *_vapostproc|*_vacompositor|*_vk*)
      echo "skip $name (needs GPU hardware or driver)"
      skip=$((skip + 1))
      continue
      ;;
  esac

  log="$tmp/$name.log"
  if timeout 300 "$t" >"$log" 2>&1; then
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
