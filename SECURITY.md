# Security policy

This is a research archive: documentation, verification scripts, and data.
It is not a deployed service and has no runtime attack surface beyond what
you execute locally yourself.

## Scope

The verification pipeline compiles and runs a C++ scanner and executes
Python scripts. As with any research code, review before running in a
sensitive environment. All numerical certificates are deterministic and
their outputs are committed, so verification does not require trusting any
pre-built artifact — the scanner is rebuilt from source by the reproduction
script itself.

## Reporting

If you find a security-relevant issue (e.g., in reproduction infrastructure),
please open a GitHub security advisory on this repository rather than a
public issue. For correctness issues in the mathematics, open a regular
issue — those are welcome in the open.
