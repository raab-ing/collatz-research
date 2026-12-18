# Contributing and independent review

Our primary goal is a written proof or disproof of the Collatz conjecture. Contributions can settle a lemma, identify a failed inference, reproduce a certificate, or correct an attribution. The current approach asks whether every integer greater than 1 eventually reaches a smaller value. [Research state](docs/STATE.md) · [First-descent argument](research/first-descent.md) · [Sources](docs/SOURCES.md)

**Lean and tests are banned until there is an initial proof or disproof of the full Collatz conjecture.** This applies to partial lemmas, experiments, and CI. Do not add test suites or CI jobs that run them. The replay commands in the notes reproduce each committed output.

## Mathematical contributions

| Contribution | What a reader needs to check it |
| --- | --- |
| Written proof or partial result | State the claim, hypotheses, and set of starting values. Specify whether an odd step ends at $3n+1$ or includes the forced halving. Give the argument in `research/` and identify any case still open. |
| Counterexample or proof gap | Quote the precise inference. Give a starting value or family that violates it, or identify the implication that still needs proof. |
| Independent review | Link the revision and statement you read. Say which steps you checked, which assumptions they use, and where your review stopped. Credit the authors of the argument and its source lemmas. |

For example, $2^k-1$ takes $k$ consecutive rising shortcut steps for every $k \ge 2$. That family refutes a proposed *common* depth for first descent. A proof can still allow the depth to depend on the start. A disproof of Collatz itself must establish that some positive orbit never reaches 1. [Prefix calculation](research/first-descent.md)

Use the mathematical issue form for a specific statement or gap. An approach still taking shape can be discussed on the research board. [Mathematical issue](https://github.com/1337isnot1337/collatz/issues/new?template=research.yml) · [Discussions](https://github.com/1337isnot1337/collatz/discussions)

## Reproducing a computation

Our secondary goal is a faster algorithm for exhaustive verification. For a proposed sieve or shortcut, explain why it accounts for every start it skips. To report a speedup, compare against a named verifier over the same range on the same hardware and give the commands and elapsed times for both runs, including any precomputation. [Existing verification algorithms](docs/prior-art/computational-records.md#exhaustive-intervals-and-arithmetic-sieves)

Give the map, inputs or residue classes, stopping rule, and exact command. If a replay differs, report the first differing iterate or certificate entry. For a change to a generator, include its regenerated output and state the mathematical claim the check supports. [Depth-12 certificate](results/descent-depth-12.json) · [Reproduction issue](https://github.com/1337isnot1337/collatz/issues/new?template=reproduction.yml)

If you change a generator or a committed output, regenerate the output from the repository root and compare it byte for byte. Report the command and its result in the pull request or checkpoint.

```sh
python3 scripts/merger_sieve.py | cmp - results/merger-depth-12.json
```

## Landing a contribution

`main` is the sole long-lived branch. Maintainers can commit verified checkpoints directly to `main`. All other branches are temporary. Delete an experiment branch when the work ends. GitHub automatically deletes merged pull request branches in this repository.

When a claim changes, update its proof or computation and revise the corresponding entry in the [research state](docs/STATE.md). Keep the attribution, scope, and remaining proof obligation with the argument. Record literature findings in the [prior-art index](docs/prior-art/README.md).

Keep the [root README](README.md) within 4 KiB. Edit its existing text when the overall status changes, a featured result needs correction, or readers need a new entry point. Put individual lemmas, benchmark runs, and handoffs in their topic notes.
