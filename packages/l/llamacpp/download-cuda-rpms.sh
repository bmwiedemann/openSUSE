#!/usr/bin/env bash
# Download only the NVIDIA CUDA 13.4 RPMs needed to build llama.cpp for Leap 16.0.
# Usage: ./download-cuda-rpms.sh [destination-directory]
set -euo pipefail

if (( $# > 1 )); then
    printf 'Usage: %s [destination-directory]\n' "$0" >&2
    exit 2
fi

destination=${1:-"$HOME/cuda-13.4-leap16"}
mkdir -p "$destination/repos" "$destination/services" "$destination/cache" "$destination/rpms"

# zypper download does not resolve dependencies. Keep this list in sync with
# the NVIDIA dependencies of nvcc, cudart-devel, driver-devel and cublas-devel.
# Ordinary Leap build dependencies come from OBS during osc build.
cuda_repo=https://developer.download.nvidia.com/compute/cuda/repos/suse16/x86_64/
zypper --non-interactive --gpg-auto-import-keys \
    --reposd-dir "$destination/repos" \
    --servicesd-dir "$destination/services" \
    --cache-dir "$destination/cache" \
    --pkg-cache-dir "$destination/rpms" \
    --disable-system-resolvables \
    --plus-repo "$cuda_repo" \
    download \
    cccl-13-4 \
    cuda-crt-13-4 \
    cuda-cudart-13-4 \
    cuda-cudart-devel-13-4 \
    cuda-culibos-devel-13-4 \
    cuda-driver-devel-13-4 \
    cuda-nvml-devel-13-4 \
    cuda-nvcc-13-4 \
    cuda-toolkit-13-4-config-common \
    cuda-toolkit-13-config-common \
    cuda-toolkit-config-common \
    libcublas-13-4 \
    libcublas-devel-13-4 \
    libnvptxcompiler-13-4 \
    libnvvm-13-4

printf 'Downloaded RPMs to %s\n' "$destination/rpms"
