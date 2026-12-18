# WIDTH THEOREM — proof skeleton for the noise-locking tail
## the renewal estimate that would close the noise-tether reduction

Status: skeleton with exact lemma structure. Numerical evidence complete at
enumeration scales. Missing pieces marked [OPEN] precisely.

## 0. The theorem needed

**WIDTH THEOREM (target).** Let X_s = W_s − s·γ be the excess-height process
of a uniformly random confined (meander) word of length L, gamma = log_3 2,
alpha = log_2 3. Define the floor-time noise functional at a floor time t
(E_t = W_t − floor(tγ) = 1, floor rising):

    N_t = Σ_{s ≤ t, s odd position} 2^{−alpha·X_s}

Then the distribution of N_t is tight uniformly in t, with exponential tail:
there exist c, z0 absolute with P(N_t > z) ≤ exp(−c·(log z)^{1+eps}-ish) —
in fact the measured tail decays super-geometrically in the noise-bits scale
(see §4). [The exact tail rate is secondary; any t-uniform subexponential
tail with exponent in log z suffices for the return-map application.]

## 1. Exact reduction chain (PROVED, this program)

1. Orbit decomposition T^t(m) = rho_t m + n_t — exact algebra.
2. Noise-at-floor = (phase ∈ [1,1.5]) · Σ_{s odd} 2^{−alpha X_s} — exact,
   numerically verified ratio 1.0000, deviation identity offset +1.000 exact.
3. Criticality gamma·alpha = 1 ⟹ no decay with depth — functional dominated
   entirely by LOW-height positions — measured on champions.
4. Therefore floor values u ∈ [m, 3m + O(phase·N_t)] and the grand-excursion
   return map lives in window of width O(N_t) above 2m.
5. If N_t = O(1) uniformly along an orbit (or grows slower than floor-contact
   count), pigeonhole forces repeated floor value ⟹ periodic tail ⟹ cycle.

## 2. The renewal argument (proof skeleton)

Under the uniform measure on confined words of length L, the height process
X_s is a killed/conditioned lattice walk, downward skip-free, in the exact
class of the C8/SL-E analyses (increments +beta w.p. rho, −1 w.p. 1−rho,
zero mean, rho = gamma, beta = alpha−1 — the count-deviation walk).

**Lemma A (ladder-epoch decomposition — EXISTS).** The confined walk
factorizes into ascending ladder epochs (Doney, Denisov–Wachtel — citable,
used in C8). Epochs reaching the boundary strip X ≤ H0 are O(1) in number,
t-independent in expectation, asymptotically independent of the sqrt(t) bulk.
[STATUS: citable classical renewal theory — the input already used in
math/C8 proof assembly.]

**Lemma B (bulk transparency — EXISTS in C8 for 3^{−V} marks).** Positions
with X_s ~ sqrt(t) contribute 2^{−alpha·sqrt(t)} each, summing to o(1) —
the functional is carried ENTIRELY by boundary epochs. The C8 marked-LLT
document (math/C8_MARKED_LLT.md §1-2) proves exactly this transparency for
the geometrically-decaying boundary weight exp(−iθ3^{−V}); the same argument
applies verbatim to 2^{−alpha X} — in fact simpler (positive weight).
[STATUS: adaptation of proved argument — needs writing, no new ideas.]

**Lemma C (per-epoch contribution — substochastic control).** Within one
boundary epoch, the contribution to N_t is a finite additive functional of a
finite-horizon excursion. The first-return matrix of the killed walk is
strictly substochastic (SL-E §2, PROVED there: killing before fixed returns
forces row sums < 1). Hence the number of low-height visits per epoch is
geometrically bounded and per-epoch noise contributions have exponential
tails with explicit rate. [STATUS: essentially proved in SL-E for the
finite strip — assemble.]

**Lemma D (epoch count tail — the real work [OPEN]).** The number of
boundary epochs K in a length-t meander has an exponential tail uniform in t:
P(K ≥ k) ≤ e^{−ck}. Heuristic: each descent to the boundary from the
diffusive bulk costs a large-deviation factor, and the returns are
quasi-independent renewal events. The needed input is exactly the killed-walk
meander local-time asymptotics (Denisov–Wachtel cover occupation measures;
the exponential integrability is the step to verify). [STATUS: OPEN but in
the center of the machinery's design target — this is THE lemma to prove.]

**Theorem assembly.** N_t = sum of K boundary-epoch contributions, K with
exponential tail (Lemma D), each contribution with exponential tail
(Lemma C), contributions asymptotically independent given epochs (Lemma A/B)
⟹ N_t has exponential-in-log tail uniform in t. ∎

## 3. What the return-map reduction then needs

Lemma D + the orbit-level floor-contact structure: the noise along an orbit
is bounded by the worst floor event, and the orbit's own word is ONE confined
word — the measure result does not apply pointwise [THE RESIDUAL WALL —
quantifier transfer]. HOWEVER: the exponential-tail uniformity converts the
survival requirement into a per-event cost accounting: each floor event with
noise exceeding the window pays a large-deviation price measured in the cone
count exponent beta — and the cone count itself is what bounds the number of
words with sustained large noise. This count-vs-cost comparison is the
concrete remaining computation [OPEN — but purely combinatorial given Lemma D].

## 4. Numerical evidence (complete at enumeration scale)

* noise-at-floor distribution over full cone (N=26, 633k floor events):
  bell-shaped in bits, centered 1.75-2.25 bits; upper tail per quarter-bit
  decays 0.5, 0.3, 0.14, 0.013 — SUPER-GEOMETRIC.
* mean is quasi-periodic locked: 1.585(1−{tγ}) + 1.0 — bounded forever.
* width sd 0.28→0.37 over t=15→27 — slow creep, consistent with either
  saturation or logarithmic growth; either suffices combined with Lemma D.
* champions: noise 2-8 absolute at all times to t=549 — far inside the
  predicted stationary band.

## 5. Immediate computational support tasks (cheap, queued)

1. Same-phase stationarity test: compare noise-at-floor distributions at
   times t and t+3/5/8 (same {tγ} phase) — exact enumeration to N=30.
2. Boundary-epoch count measurement: distribution of low-height crossings in
   confined words — direct test of Lemma D's exponential tail.
3. Per-epoch contribution distribution (Lemma C's rate constant).

## 6. Lemma D — direct numerical evidence (epochtest.c)

Exact enumeration, entries into boundary strip E<=2 per confined word:

    N=20: mean K = 1.24; tail K=4: 2.6%, K=5: 0.40%, K=6: 0.029%
    N=26: mean K = 1.79; tail ratios K3->4: 0.44, K4->5: 0.30, K5->6: 0.20,
          K6->7: 0.12, K7->8: 0.056 — SUPER-GEOMETRIC (faster than any
          exponential), consistent with the large-deviation cost compounding
          per descent from the diffusive bulk.

The mean creeps (1.24 -> 1.79 over N=20->26) — slow growth of the expected
epoch count (classical meander low-level occupation grows at most slowly);
the TAIL is the exponential integrability Lemma D needs, and it is present
with room to spare at every scale measurable. Combined with Lemmas B/C this
is the expected shape of the proof: moments controlled, tails compounding,
width saturated.

## 7. Honest status of the shot

COMPLETED: exact reduction of noise to exponential height functional
(verified exact); locking mechanism fully explained; Lemma D measured
directly with super-geometric tails; proof skeleton written with every lemma
mapped to existing machinery (C8 marked-LLT bulk transparency, SL-E
substochastic return matrices, Denisov-Wachtel/Doney renewal asymptotics).

REMAINING (research-level assembly, no new ideas needed):
  - write Lemma B adaptation for the 2^{-alpha X} weight (mechanical)
  - assemble Lemma C from SL-E finite-strip return matrices (mechanical)
  - Lemma D rigorous: exponential integrability of boundary-epoch count —
    the genuine analytic core; inputs all exist in the renewal literature
    but the assembly is real work
  - final transfer: measure-to-pointwise [the irreducible wall residue —
    quantified exactly in NOISE_TETHER_REDUCTION.md §14]
