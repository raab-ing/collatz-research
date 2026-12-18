# Giant-start Collatz peppering

The December 6–7, 2026 homelab run explored very large starts for seven hours. All **8,040 distinct starts followed to completion** reached 1. No counterexample was found. The run sampled starts and did not extend the exhaustive bound. Previous work has followed larger individual inputs. [Campaign record](../results/peppering/campaign.json) · [Prior large-input computations](../docs/prior-art/computational-records.md#very-large-individual-inputs)

We use the ordinary map $C$, which sends an odd input to $3n+1$ and halves an even input. Delay counts ordinary steps to the first 1. First descent counts ordinary steps to the first value strictly below the starting value. The shortcut map $T$ includes the forced halving in the odd step. A prefix of $j$ shortcuts with $o$ odd inputs uses $j+o$ ordinary steps. [Map conventions](../docs/SOURCES.md)

| Starting value | First descent | Ordinary steps to 1 |
| --- | ---: | ---: |
| 2,000,000,001-digit pseudorandom odd start | 3 | **48,024,773,722** |
| 1,000,000,001-digit start selected for late first descent | 1,740 | **24,011,926,478** |
| 1,000,000,001-bit start constructed to recover after steep drops | **583,282,853** | **7,811,207,467** |

Each of these trajectories used four final halvings from 16 to 1. A second implementation replayed the billion-decimal-digit start and matched its delay, recording 11 recoveries over the entire orbit. The two-billion-digit start had one full replay in the campaign. Its delay was the longest observed here. A global delay record would require every smaller start to have a strictly shorter delay. [Giant input recipes and counts](../results/peppering/giants.json) · [Irregular-prefix record](../results/peppering/irregular.json)

## Do recoveries persist beyond a selected prefix?

A recovery means an odd value falls to at most one quarter of its running odd maximum and later exceeds that maximum. The constructed billion-bit start made **5,466 recoveries** during **583,282,845** arranged ordinary steps at or above its start. Its last value in that prefix was about 1.68 parts per billion above the start. Eight more ordinary steps brought it below the start. Full replays from the start and from the end of the prefix agreed on the intervening counts.

To generate the finite pattern, sample positive halving counts with a fixed sum, then rotate the word so every partial product $3^t/2^H$ is at least one. Here $t$ is the count of odd operations and $H$ is the cumulative count of halvings in the word. The endpoint satisfies $2^H y=3^t n+A$ with a positive integer offset $A$. Solving $3^t n+A\equiv 2^H\pmod{2^{H+1}}$ fixes a starting residue with the prescribed valuations. All partial endpoints stay at or above the start by the product bound. Each intermediate ordinary halving stays at or above its odd endpoint. [Exact construction](../scripts/peppering/irregular.cpp) · [Affine parity identity](../docs/SOURCES.md#first-descent-and-parity-classes)

The fresh-continuation comparison reset the running maximum at the end of each selected prefix and observed the next **512 odd-to-odd transitions**. At least one recovery appeared in **31 of 340** continuations and **40 of 340** size-matched unconditioned controls. These counts show no recovery advantage for the selected templates in that window. Longer observed prefixes on finite inputs leave open whether any positive orbit can sustain a pattern indefinitely. [Recovery histograms](../results/peppering/campaign.json)

An inverse search constructed a separate 1,000,034-bit start from predecessors of 41. Its forward replay took **18,894,023 ordinary steps**. Same-length pseudorandom and all-ones controls took 7,221,607 and 13,420,792 steps. Backward construction from a convergent seed makes convergence certain for this example. [Starting integer as unsigned big-endian bytes](../results/peppering/inverse-start.bin)

## From a finite screen to a convergence certificate

- **Finite schedules.** The GPU screened 67,187,247,153,152 pseudorandom parity prefixes in 62,573 batches. Each schedule was ranked by recoveries or time above the start under its cumulative multiplier. The final audit independently reconstructed each batch winner's schedule on the CPU. Only the promoted integers with completed replays contribute to the full-trajectory count. [Campaign record and final GPU winners](../results/peppering/campaign.json)
- **First descent on residue classes.** Five experiments produced 150,994,944 class certificates. Each test fixes a complete odd release residue, then uses the affine endpoint to compare with the original start. For any sufficiently large start in a certified class, the strict descent occurs by ordinary step 1,784 at the latest. The integer offset bounds in the campaign record give sufficient size conditions. This excludes those starts as the least counterexample. Convergence of a smaller landing point would still need to be established. [Per-template counts and cutoffs](../results/peppering/campaign.json)
- **Full convergence on a contiguous interval.** All **1,048,576 consecutive starts** in one 4,002,384-digit interval merged onto a common trajectory by shortcut step 262,144, with the same number of odd inputs at the common shortcut depth. Each therefore reaches 1 in exactly **96,206,743 ordinary steps**. [Anchor, certificate fingerprint, and delay](../results/peppering/interval.json) · [Stage counts](../results/peppering/interval-stages.tsv)

For that interval write the starting values as $B+i$ with $0\le i<2^{20}$. At shortcut depth $j$ the grouper uses the key

$$
\left(o_j,\ T^j((B\bmod 2^j)+i)\right).
$$

Equal keys give equal complete states since $T^j(B+i)=3^{o_j}\lfloor B/2^j\rfloor+T^j((B\bmod 2^j)+i)$. Each merge also preserves the ordinary clock $j+o_j$. The starting values exceed $2^j$ at every grouping depth used, so their first visit to 1 cannot precede a merge. The parent edges suffice to connect every offset to the independently replayed anchor. This applies the usual affine path-merger sieve to a single interval of very large values. [Merger sieve background](../docs/prior-art/mergers-and-sieves.md#reconstructing-a-published-sieve)

## Replay

Run from the repository root with Python 3.11 or newer, a C++17 compiler, and GMP. The recorded homelab audit covers all batches. The commands here reproduce the selected trajectories and interval certificate from their exact inputs. The record files preserve the observed counts and input fingerprints.

```bash
set -o pipefail
replay=$(mktemp -d)
for program in wide irregular group; do
  g++ -O3 -std=c++17 "scripts/peppering/$program.cpp" -lgmpxx -lgmp -o "$replay/$program"
done

python3 scripts/peppering/input.py interval-low > "$replay/interval-low.hex"
"$replay/group" 1048576 524288 "$replay/leaders.tsv" "$replay/mapping.tsv" \
  16 32 64 128 256 512 1024 2048 4096 8192 16384 32768 \
  65536 131072 262144 524288 1048576 < "$replay/interval-low.hex" > "$replay/stages.tsv"
cut -f 1-6 "$replay/stages.tsv" | cmp - results/peppering/interval-stages.tsv
python3 scripts/peppering/verify.py "$replay/interval-low.hex" "$replay/leaders.tsv" \
  "$replay/mapping.tsv" --latest-merger
python3 scripts/peppering/input.py interval-anchor |
  "$replay/wide" 4194304 | python3 scripts/peppering/check.py interval
"$replay/wide" 131072 < results/peppering/inverse-start.bin |
  python3 scripts/peppering/check.py inverse
```

The following full replays are substantially longer. They verify the exact odd and halving counts against the recorded outputs. The wide worker stops at 1 or the saved step cap of $100$ times the input bit length plus $10,000$ ordinary steps. The irregular generator reconstructs the finite halving word and saves the start, release, and word with the recorded SHA-256 fingerprints.

```bash
python3 scripts/peppering/input.py selected |
  "$replay/wide" 134217728 | python3 scripts/peppering/check.py selected
python3 scripts/peppering/input.py control |
  "$replay/wide" 268435456 | python3 scripts/peppering/check.py control

python3 scripts/peppering/input.py irregular-high |
  "$replay/irregular" 225644606 357638239 1000000000 643021 "$replay" |
  python3 scripts/peppering/check.py prefix "$replay"
"$replay/wide" 4194304 < "$replay/start.bin" | python3 scripts/peppering/check.py irregular
"$replay/wide" 4194304 < "$replay/release.bin" | python3 scripts/peppering/check.py release
```
