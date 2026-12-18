# Exhaustive Collatz verification on CUDA

The verifier checks every positive start below $2^N$ by strict descent or merger with a smaller positive start. The default bound is $2^{50}$. It builds its sieves from scratch on each invocation. The implementation adapts Vigleik Angeltveit's recursive binary sieve, adding ternary predecessor tables, batched affine lifts and exact 16-step jumps. [Correctness argument](../../research/exhaustive-verifier.md) · [Angeltveit’s algorithm](https://arxiv.org/html/2602.10466v1) · [Upstream revision](https://github.com/vigleik0/collatz/tree/414cf394bedfd7739afd2430988b77bb0687fff5)

## Measured on the GTX 1080 Ti

| Workload | Previous version | Current version | Upstream control |
| --- | ---: | ---: | ---: |
| Every positive start below $2^{50}$ | 44.85 s | **39.22 s** | 236.44 s |
| 24 selected classes below $2^{72}$ | 9.22 s | **7.19 s** | 42.80 s |

The previous and current columns give medians of three full-process wall times for each binary on the same machine, alternating run order across rounds. The upstream values come from the earlier Angeltveit controls. The 72-bit control reuses its tables across cases with eight workers. The 24 classes contain 1,649,267,441,664 starts, half above $2^{71}$. A full-prefix runtime at $2^{72}$ remains open. [Current measurements and audits](../../results/cuda-gtx1080ti-tuned.json) · [Original full-prefix comparison](../../results/cuda-gtx1080ti.json) · [Higher-bound controls and case lists](scaling/README.md)

The full $2^{50}$ run passed 338,438,304,907 starts to the final walk and returned checksum `C52F0283`. The new mask checks the first six parities against ternary predecessor scores. Consecutive packed lookup rows reuse the preceding row in memory, and the 50-bit build looks 29 steps ahead. At 72 bits, most jumps use a 96-bit intermediate with a 128-bit path for larger values. Checksum comparisons use identical sieve settings. [Derivation of the six-step mask](../../research/exhaustive-verifier.md#combining-the-first-six-parities-with-ternary-residues)

## Build and run

From the repository root on a Linux NVIDIA host with CUDA and the GMP C++ development headers and libraries, build for the GPU's compute capability. The GTX 1080 Ti uses `sm_61`, and CUDA 12.9 supports that target. On homelab, `nvcc` is in `/usr/local/cuda/bin`. The CUDA source and its CPU replay are distributed under GPLv3. [License](COPYING)

```sh
nvcc -std=c++17 -O3 -arch=sm_61 verification/cuda/verify.cu -lgmpxx -lgmp -o collatz-verify
./collatz-verify
./collatz-verify --audit
```

The full run prints the bound, the number of surviving starts handed to the final trajectory calculation, the XOR of their terminal shifted endpoints (low 32 bits), the number of high starts replayed with GMP, and elapsed seconds. A GMP replay contributes the low 32 bits of the original start to the checksum. The program reports an error if the exact-replay queue exceeds 4,096 entries per case, or 131,072 at 72 bits. Treat the count and checksum together as replay diagnostics. The audit reconstructs all predecessor scores by a reverse recurrence and compares four entire residue classes with direct scalar CPU iteration. It also checks all 8,503,056 entries of the six-step mask and exercises the GPU-to-GMP handoff at a known high endpoint.

Build with `-DVERIFY_BITS=49`, for example, to change the bound. Full-prefix mode supports $40\le N\le54$. At 60 and 72 bits the current build accepts `--cases FILE` and `--audit`. A case file has six integers per row in Angeltveit’s format, with prefix depth at most $N-22$. At 50 bits the 55-row `cases_tiny` partition reproduces the full-root count and checksum. At the 50-bit default, constructing the 29-step lookahead tables uses 2 GiB of GPU memory plus the remaining verifier data and CUDA context. Compiling with `-DLOOKAHEAD_BITS=27` reduces that table-construction footprint to 512 MiB.

```sh
nvcc -std=c++17 -O3 -arch=sm_61 -DVERIFY_BITS=72 verification/cuda/verify.cu -lgmpxx -lgmp -o collatz-verify-72
./collatz-verify-72 --cases verification/cuda/scaling/sample72
```

## Reproduce the tuning comparison

To run both revisions, use an upstream checkout containing commit `414cf394` and a fresh output directory. Run the commands from the repository root. The driver builds the historical binaries from pinned sources and includes initialization and arbitrary-precision replay in the measured processes.

```sh
scripts/cuda_scaling/benchmark_tuned.sh /path/to/angeltveit-collatz "$(mktemp -d)"
```

The original log archive also regenerates the published summary on a machine without CUDA.

```sh
replay=$(mktemp -d)
tar -xzf results/cuda-scaling/tuned-measurements.tar.gz -C "$replay"
python3 scripts/cuda_scaling/summarize_tuned.py "$replay" | cmp - results/cuda-gtx1080ti-tuned.json
```

## Reproduce the upstream timing

Both implementations run on one GPU. The upstream driver follows the author's recommendation to share it between eight processes. It times all 55 cases, checks the upstream checksum, and replays any large starts it reports. Compilation is outside both timings. Runtime initialization and sieve construction are inside both.

```sh
git clone https://github.com/vigleik0/collatz.git /tmp/angeltveit-collatz
git -C /tmp/angeltveit-collatz checkout --detach 414cf394bedfd7739afd2430988b77bb0687fff5
sed 's/const u32 MAXBITS = 45;/const u32 MAXBITS = 50;/' /tmp/angeltveit-collatz/collatz_cudav7.cu > /tmp/angeltveit-50.cu
nvcc -std=c++17 -O3 -arch=sm_61 -maxrregcount=34 /tmp/angeltveit-50.cu -o /tmp/angeltveit-50
python3 scripts/benchmark_cuda_reference.py /tmp/angeltveit-50 /tmp/angeltveit-collatz/cases_tiny
```

The upstream code records a rolling hash during each trajectory and reports starts crossing a peak threshold. The optimized code produces a convergence checksum and only replays high endpoints needed for its arithmetic. The comparison measures exhaustive convergence from 1 on the stated hardware. [Measured runs and replay values](../../results/cuda-gtx1080ti.json)
