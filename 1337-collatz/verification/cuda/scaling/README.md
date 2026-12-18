# Exhaustive verifier performance on selected residue classes

The table records the first higher-bound experiment. A subsequent tuning pass reran the 72-bit sample and the complete 50-bit prefix. [Current implementation and measurements](../README.md#measured-on-the-gtx-1080-ti)

Each program processes the same disjoint classes of positive starts below the stated bound. A row with prefix $r$ and depth $k$ represents every $r+j2^k<2^N$ for $j\ge0$. The full-prefix benchmark at $2^{50}$ covered every positive start. The higher-bound experiment measures the classes listed below, so it supplies neither a contiguous verification record nor a timing for an entire prefix at those bounds. [Full-prefix benchmark](../README.md) · [Machine-readable scaling results](../../../results/cuda-scaling/summary.json)

| Bound | Classes | Starting values represented | Optimized | Upstream, eight persistent workers | Speedup |
| --- | ---: | ---: | ---: | ---: | ---: |
| $2^{54}$ | 32 | 13,606,456,393,728 | 21.11 s | 99.68 s | 4.72× |
| $2^{60}$ | 64 | 3,685,081,939,968 | 11.20 s | 37.60 s | 3.36× |
| $2^{72}$ | 24 | 1,649,267,441,664 | 9.13 s | 42.80 s | 4.69× |

The machine had one NVIDIA GeForce GTX 1080 Ti and an Intel Core i7-9700F. Timings include table construction, GPU work and CPU replay of high trajectories. The 72-bit case took 9.14, 9.09 and 9.13 seconds in three runs. Both experimental widths reproduced scalar CPU results on 16,777,216 starts apiece. The upstream control retains its rolling trajectory hash and excursion reporting. Its persistent workers reproduce every original upstream case hash and kernel count, and the same set of flagged starts. [Measurements, case outputs and audit logs](../../../results/cuda-scaling/measurements.tar.gz)

The 54-bit run uses the released verifier. The 60-bit experiment widens a product when lifting prefixes. The 72-bit experiment uses 128-bit starts and affine arithmetic and queues up to 131,072 starts per case for exact GMP replay. In the measured 72-bit run, 31,982 starts needed replay. A start is settled when it descends or meets the orbit of a smaller positive start. The induction step assumes convergence for those smaller starts. [Mathematical argument](../../../research/exhaustive-verifier.md) · [60-bit source changes](width-60.patch) · [72-bit source changes](width-72.patch)

For 54 and 60 bits we selected row $\lfloor(2i+1)L/(2s)\rfloor$, counting from zero, for $0\le i<s$ from the pinned upstream files. Here $L$ is the file's row count and $s$ is 32 for `cases_small` and 64 for `cases_big`. At 72 bits we drew depth-36 prefixes using seed 720050 until 24 survived the upstream prefix rules. Half of their starts lie above $2^{71}$. [54-bit cases](sample54) · [60-bit cases](sample60) · [72-bit cases](sample72) · [72-bit case generator](../../../scripts/cuda_scaling/sample72.py)

## Reproduce the measurements

From the repository root, use a Linux host with CUDA 12.9, GMP development headers, Git, GNU patch and GNU time. The preparation script reads both pinned revisions from Git and applies the source changes used for the measurements. The reference code is Vigleik Angeltveit’s CUDA implementation. The source changes to the CUDA verifiers are distributed under GPLv3. [Upstream revision](https://github.com/vigleik0/collatz/tree/414cf394bedfd7739afd2430988b77bb0687fff5) · [License](../COPYING)

```bash
repo=$PWD
work=$(mktemp -d)
git clone https://github.com/vigleik0/collatz "$work/upstream"
scripts/cuda_scaling/prepare.sh "$work/upstream" "$work/build"
cd "$work/build"
for bits in 54 60 72; do
    nvcc -std=c++17 -O3 -arch=sm_61 -DVERIFY_BITS=$bits "opt$bits.cu" -lgmpxx -lgmp -o "opt$bits"
    for variant in base warm; do
        nvcc -std=c++17 -O3 -arch=sm_61 -maxrregcount=34 "$variant$bits.cu" -o "$variant$bits"
    done
    ./opt$bits --audit
    /usr/bin/time -f '%e' ./opt$bits --cases sample$bits
    python3 "$repo/scripts/cuda_scaling/time_cases.py" "$bits" > "base$bits.json"
    python3 "$repo/scripts/cuda_scaling/warm.py" "$bits"
done
```

To regenerate the published summary from the original measurements, run from the repository root. The comparison checks the saved timing summary byte for byte.

```bash
repo=$PWD
replay=$(mktemp -d)
tar -xzf results/cuda-scaling/measurements.tar.gz -C "$replay"
cp verification/cuda/scaling/sample{54,60,72} "$replay"
(cd "$replay" && python3 "$repo/scripts/cuda_scaling/summarize.py") | cmp - results/cuda-scaling/summary.json
python3 scripts/cuda_scaling/sample72.py | cmp - verification/cuda/scaling/sample72
```
