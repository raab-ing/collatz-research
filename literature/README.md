# literature/ — reviews and source analyses

Our own literature notes only. Third-party manuscripts, preprint sources, and
external project trees are **not redistributed** here (removed in the December
2026 wind-down; they remain in git history and at their public sources).

## What's here

- `LITERATURE_SWEEP_2026-12.md` — the literature sweep (our notes)
- `PRIOR_ART_STRUCTURED_PARITY.md` — structured-parity prior art (our notes)

## External analyses consulted during the program

During the wind-down audit, a set of documents previously held here under
`ref_*.md` / `collatz_STATE_ref.md` was identified as **verbatim copies of
third-party documents** from Cinna Davis's independent 1337-collatz project
(MIT license, <https://github.com/1337isnot1337/collatz>) — specifically its
`docs/STATE.md`, `docs/prior-art/stopping-times.md`,
`docs/prior-art/forward-density.md`, and `research/` analyses (transfer
operator, cycle dispersion, modular determinants, finite orbit statistics,
left-to-solve hypotheses). They are **not this repository's work** and were
removed. Readers interested in those analyses — which are genuinely excellent,
including a falsification of an external spectral-gap claim and a demolition
of a false cycle-exclusion claim — should read them at the source, where they
are maintained by their author.

The same applies to Elias De Jesús's **terras-first-crossing** realizer-bounds
project (81-run theorem; Zenodo DOI 10.5281/zenodo.24231555, CC BY 4.0),
previously vendored here as a nested clone.

## Key external sources cited in the program

- Tarasov, *Asymptotic expansions for random walks conditioned to stay
  positive with arbitrary endpoints*, arXiv:2610.33612 — the pinned
  killed-kernel expansion at the center of the extraction program
- Denisov–Tarasov–Wachtel, arXiv:2401.09929 — expansions for conditioned walks
- Denisov & Wachtel — random walks in cones (the killed-walk framework)
- Terras, Everett, Lagarias — the classical stopping-time/density tradition
- Tao 2019 — almost-all-orbits logarithmic-density result
- Chim, arXiv:2509.07617 — the divisibility-certificate theorem cited as a
  black box in the wall-side density pipeline
- OpenAI's Collatz preprint series (Witt-jet/adelic machinery) — assessed in
  `wall/OPENAI_MACHINERY.md`
