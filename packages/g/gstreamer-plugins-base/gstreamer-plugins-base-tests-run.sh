#!/bin/sh
# Run the installed gst-check testsuite for gstreamer-plugins-base.
set -u

here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d "${TMPDIR:-/tmp}/gstreamer-plugins-base-tests.XXXXXX") || exit 1
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
cd "$tmp" || exit 1

prefix=$(dirname "$(dirname "$here")")
plugin_dir=
for d in "$prefix/lib64/gstreamer-1.0" "$prefix/lib/gstreamer-1.0"; do
  if [ -d "$d" ]; then plugin_dir=$d; break; fi
done

export LC_ALL=C.UTF-8
unset GST_PLUGIN_PATH GST_PLUGIN_PATH_1_0
unset GST_PLUGIN_SYSTEM_PATH GST_PLUGIN_SYSTEM_PATH_1_0
export GST_TAG_LICENSE_TRANSLATIONS_DICT="$here/data/license-translations.dict"
export GST_REGISTRY="$tmp/registry.bin"
if [ -n "$plugin_dir" ]; then
  export GST_PLUGIN_LOADING_WHITELIST="gstreamer:gst-plugins-base@$plugin_dir"
else
  export GST_PLUGIN_LOADING_WHITELIST="gstreamer:gst-plugins-base"
fi
export GST_STATE_IGNORE_ELEMENTS="cdio cdparanoiasrc libvisual_ alsasrc alsasink"
export CK_DEFAULT_TIMEOUT=30
export XDG_RUNTIME_DIR="$tmp/xdg"
mkdir -p "$XDG_RUNTIME_DIR"
chmod 700 "$XDG_RUNTIME_DIR"

is_gl_test() {
  case "$1" in
    elements_glfilter|elements_glimagesink|elements_glmixer|elements_glstereo|\
    libs_gstglcolorconvert|libs_gstglcontext|libs_gstglheaders|\
    libs_gstglmemory|libs_gstglquery|libs_gstglshader|libs_gstglslstage|\
    libs_gstglupload|pipelines_gl_launch_lines)
      return 0 ;;
  esac
  return 1
}

# The GL binaries need a GL context, which depends on the host (a driver plus
# a working GLX or EGL display). Probe once with the context test instead of
# skipping them up front, so they run wherever a context can be created.
gl_probe=libs_gstglcontext
gl_ok=0
if [ -x "$here/bin/$gl_probe" ] && \
   timeout 300 "$here/bin/$gl_probe" >"$tmp/gl-probe.log" 2>&1; then
  gl_ok=1
fi

pass=0
fail=0
skip=0

for t in "$here"/bin/*; do
  [ -x "$t" ] || continue
  name=${t##*/}
  if is_gl_test "$name"; then
    if [ "$gl_ok" -eq 0 ]; then
      echo "skip $name (no working OpenGL driver: GL context probe failed)"
      skip=$((skip + 1))
      continue
    fi
    if [ "$name" = "$gl_probe" ]; then
      echo "PASS $name"
      pass=$((pass + 1))
      continue
    fi
  fi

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
