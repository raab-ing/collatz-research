# Research instructions

Use `main` as the only long-lived branch. Every other branch is temporary. See the [contribution guide](CONTRIBUTING.md) for the branch lifecycle.

**Lean and tests are banned until there is an initial proof or disproof of the full Collatz conjecture.** Develop the mathematical argument on paper and keep it in `research/`. This rule also applies to partial lemmas, experiments, and CI. Do not add unit tests, a test directory, or CI jobs that run them.

Keep one place for each kind of material. Written arguments go in `research/`, and the [research state](docs/STATE.md) links each one. Literature and agent-site reviews go in `docs/prior-art/`, and its [index](docs/prior-art/README.md) links each file. Extend an existing topic file before starting a new one. The map conventions and core sources stay in the [source guide](docs/SOURCES.md).

Omit the root README from routine checkpoints. Revise its existing overview only when the project's overall status, a featured result, or a reader entry point changes. Follow the [contribution guide](CONTRIBUTING.md#landing-a-contribution) for where to record each finding.

Include public research repositories in prior-art searches. Search GitHub for the map and the specific lemma, obstruction, or certificate under its alternate names. Follow paper-to-code links, forks, and open pull requests. Pin the revision and compare its exact hypotheses, clocks, proof, and evidence before relying on a result. Record the source, author credit, limitations, and any independent replay in the [prior-art index](docs/prior-art/README.md).

Read the [research state](docs/STATE.md) and [source guide](docs/SOURCES.md) before extending a result. Specify the map and preserve the quantifiers, especially the dependence of a stopping time on its start and the density measure in a cited theorem. State which step of a proposed proof remains open. Record a failed implication with a counterexample or an explanation of the gap.

Use targeted Python experiments to test specific claims. Put deterministic scripts in `scripts/` and replayable outputs in `results/`. Record the command, inputs, stopping rule, and the claim the experiment tests. A note that cites a committed output gives the command that regenerates it, for example `python3 scripts/merger_sieve.py | cmp - results/merger-depth-12.json`.
