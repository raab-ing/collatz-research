#!/usr/bin/env bash
# Reproduce the paired timings and audit files, using one GPU sequentially.
set -euo pipefail
if [[ $# != 2 ]]; then
    echo "usage: $0 UPSTREAM_CHECKOUT OUTPUT_DIRECTORY" >&2
    exit 2
fi
repo=$(git -C "$(dirname "$0")" rev-parse --show-toplevel)
upstream=$(realpath "$1")
mkdir -p "$2"
out=$(realpath "$2")
"$repo/scripts/cuda_scaling/prepare.sh" "$upstream" "$out/build"
cd "$out"
git -C "$upstream" show 414cf394bedfd7739afd2430988b77bb0687fff5:cases_tiny > build/cases_tiny
compiler=( "${NVCC:-nvcc}" -std=c++17 -O3 -arch=sm_61 )
for bits in 40 49 50 51 54 60 72; do
    "${compiler[@]}" "-DVERIFY_BITS=$bits" "$repo/verification/cuda/verify.cu" -lgmpxx -lgmp -o "build/new$bits"
done
"${compiler[@]}" -DVERIFY_BITS=50 build/opt54.cu -lgmpxx -lgmp -o build/old50
"${compiler[@]}" -DVERIFY_BITS=72 build/opt72.cu -lgmpxx -lgmp -o build/old72
(cd "$repo" && sha256sum verification/cuda/{verify.cu,audit.hpp}) > sources.sha256
for bits in 50 72; do
    "build/new$bits" --audit > "audit$bits.log"
done
for trial in 1 2 3; do
    order=(old new)
    if [[ $trial == 2 ]]; then order=(new old); fi
    for version in "${order[@]}"; do
        for bits in 50 72; do
            args=()
            if [[ $bits == 72 ]]; then args=(--cases build/sample72); fi
            name=$version$bits-$trial
            /usr/bin/time -f '%e' -o "$name.wall" "build/$version$bits" "${args[@]}" > "$name.log"
        done
    done
done
for bits in 40 49 51 54 60; do
    "build/new$bits" --audit > "audit$bits.log"
done
for bits in 54 60; do
    /usr/bin/time -f '%e' -o "new$bits-1.wall" "build/new$bits" --cases "build/sample$bits" > "new$bits-1.log"
done
build/new50 --cases build/cases_tiny > partition50.log
python3 "$repo/scripts/cuda_scaling/summarize_tuned.py" "$out" > summary.json
