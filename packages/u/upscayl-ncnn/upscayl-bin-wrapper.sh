#!/bin/sh
# upscayl-bin resolves its model directory relative to the current working
# directory. Run it from its data directory so the bundled models are found.
cd @LIBEXECDIR@/upscayl-ncnn || exit 1
exec ./upscayl-bin "$@"
