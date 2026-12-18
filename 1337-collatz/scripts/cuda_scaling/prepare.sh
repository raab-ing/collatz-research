#!/usr/bin/env bash
# Prepare the exact sources and inputs for the December 2026 scaling benchmark.
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "usage: $0 UPSTREAM_CHECKOUT BUILD_DIR" >&2
    exit 2
fi
upstream=$(realpath "$1")
mkdir -p "$2"
build=$(realpath "$2")
repo=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
assets=$repo/verification/cuda/scaling
base_rev=349fa8bc18742db0f952f18c9a2e802ea44bb320
upstream_rev=414cf394bedfd7739afd2430988b77bb0687fff5
cd "$build"
for bits in 54 60 72; do
    git -C "$repo" show "$base_rev:verification/cuda/verify.cu" > "opt$bits.cu"
    git -C "$repo" show "$base_rev:verification/cuda/audit.hpp" > "audit$bits.hpp"
    if [[ $bits == 54 ]]; then
        cp audit54.hpp audit.hpp
    else
        patch --batch --fuzz=0 -p1 < "$assets/width-$bits.patch"
    fi
    git -C "$upstream" show "$upstream_rev:collatz_cudav7.cu" |
        sed "s/const u32 MAXBITS = 45;/const u32 MAXBITS = $bits;/" > "base$bits.cu"
    cp "base$bits.cu" "warm$bits.cu"
    patch --batch --fuzz=0 "warm$bits.cu" < "$assets/persistent-workers.patch"
    cp "$assets/sample$bits" .
done
