#!/bin/sh
# Run the installed llama.cpp test programs against the installed libraries.
# The install paths are substituted when the package is built.
set -u

here=$(cd "$(dirname "$0")" && pwd)
bindir='@BINDIR@'
libdir='@LIBDIR@'

tmp=$(mktemp -d "${TMPDIR:-/tmp}/llamacpp-tests.XXXXXX") || exit 1
trap 'rm -rf "$tmp"' EXIT HUP INT TERM

case "$(locale -a 2>/dev/null)" in
    *C.utf8*|*C.UTF-8*) export LC_ALL=C.UTF-8 ;;
    *) export LC_ALL=C ;;
esac
export LD_LIBRARY_PATH="$libdir${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

pass=0
fail=0
skip=0
seq=0

# run LABEL COMMAND [ARGS...]
run() {
    label=$1
    shift
    seq=$((seq + 1))
    rundir=$tmp/$seq
    log=$tmp/$seq-$label.log
    mkdir -p "$rundir"
    ( cd "$rundir" && timeout "${TMO:-900}" "$@" ) >"$log" 2>&1
    rc=$?
    if [ "$rc" -eq 0 ]; then
        pass=$((pass + 1))
        printf 'ok %s\n' "$label"
    elif [ "$rc" -eq 77 ]; then
        skip=$((skip + 1))
        printf 'skip %s (test reported skip)\n' "$label"
    else
        fail=$((fail + 1))
        printf 'not ok %s (rc=%s)\n' "$label" "$rc"
        sed 's/^/    /' "$log"
    fi
}

# Generated dummy models: no network, no external model files.
mkdir -p "$tmp/gen-models" "$tmp/gen-fp8" "$tmp/gen-fp8kv" "$tmp/gen-spec"
TMO=3600 run test-generate-models "$bindir/test-llama-archs" -o "$tmp/gen-models"
TMO=3600 run test-llama-context "$bindir/test-llama-context" --models "$tmp/gen-models"
TMO=1800 run test-autorelease "$bindir/test-autorelease" "$tmp/gen-models/llama-dense.gguf"

TMO=1800 run test-generate-fp8-models "$bindir/test-llama-archs" -a llama -s 1 -o "$tmp/gen-fp8"
TMO=1800 run test-fp8-requantize "$bindir/test-fp8" --models "$tmp/gen-fp8"

TMO=1800 run test-generate-fp8-kv-models "$bindir/test-llama-archs" -a "^(llama|gemma3)$" -s 1 -o "$tmp/gen-fp8kv"
TMO=1800 run test-fp8-kv "$bindir/test-fp8" --models "$tmp/gen-fp8kv" --kv

TMO=1800 run test-generate-speculative-target "$bindir/test-llama-archs" -a llama -s 999 -o "$tmp/gen-spec"
TMO=1800 run test-speculative-rejection-sampling "$bindir/test-speculative-rejection-sampling" -m "$tmp/gen-spec/llama-dense.gguf"

# Self-contained test programs (no arguments, no network, no model download).
TMO=1800 run test-backend-ops "$bindir/test-backend-ops"
run test-backend-tensor "$bindir/test-backend-tensor"
run test-backend-sched "$bindir/test-backend-sched"
run test-alloc "$bindir/test-alloc"
TMO=1800 run test-gguf "$bindir/test-gguf"
run test-mtmd-c-api "$bindir/test-mtmd-c-api"
run test-peg-parser "$bindir/test-peg-parser"
run test-chat-peg-parser "$bindir/test-chat-peg-parser"
run test-opt "$bindir/test-opt"
run test-sleep "$bindir/test-sleep"
run test-tiled-mulmat "$bindir/test-tiled-mulmat"
run test-sampling "$bindir/test-sampling"
run test-unicode "$bindir/test-unicode"
run test-reasoning-budget "$bindir/test-reasoning-budget"
run test-grammar-parser "$bindir/test-grammar-parser"
run test-grammar-integration "$bindir/test-grammar-integration"
run test-llama-grammar "$bindir/test-llama-grammar"
run test-batch-alloc "$bindir/test-batch-alloc"
run test-json-schema-to-grammar "$bindir/test-json-schema-to-grammar"
run test-json-schema "$bindir/test-json-schema"
run test-log "$bindir/test-log"
run test-quantize-target "$bindir/test-quantize-target"
run test-kv-cache "$bindir/test-kv-cache"
run test-chat-template "$bindir/test-chat-template"
run test-server-component "$bindir/test-server-component"
TMO=1800 run test-model-resolution "$bindir/test-model-resolution"

# The two TTS template cases read models/templates from the build tree. Run
# the rest of test-jinja and name the skipped cases.
skip=$((skip + 1))
printf 'skip test-jinja/tts template zonos3 (needs models/templates from the source tree)\n'
skip=$((skip + 1))
printf 'skip test-jinja/tts template music3 (needs models/templates from the source tree)\n'
run test-jinja "$bindir/test-jinja" '^(?!.*tts template (zonos3|music3)).*'

printf 'SUMMARY: pass=%d fail=%d skip=%d\n' "$pass" "$fail" "$skip"

[ "$pass" -gt 0 ] || exit 1
[ "$fail" -eq 0 ] || exit 1
exit 0
