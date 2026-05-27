# Handoff

Read `PROBLEM.yaml` first. The initial first artifact was:

Draft a Lean certificate interface for RSA semiprime relation artifacts covering square congruence, nontrivial gcd, and exact divisor-product checks, then replay the P003-W03 theorem shape in a reusable file.

P011-W01 produced the standalone Lean file
`workstreams/P011-W01-factor-certificate-kernel/factor_certificate_kernel.lean`
and result note
`workstreams/P011-W01-factor-certificate-kernel/RESULT.md`. The checked claim
is limited to verification of supplied square-congruence gcd certificates and
direct divisor-product certificates on toy examples.

Manager review at 2026-05-21T18:34:04Z re-ran the Lean check and forbidden-token
scan. W01 is sufficient to keep the route active because it adds direct
divisor-product coverage beyond P003's two gcd-boundary theorems.

P011-W02 completed the format/precheck step. The workstream
`workstreams/P011-W02-certificate-format-spec/` contains:

- `CERTIFICATE_FORMAT.md` for `p011-factor-certificate-v1`;
- `valid_certificates.json` with valid minus-gcd, plus-gcd, and direct-product
  toy fixtures;
- `invalid_certificates.json` with a direct-product negative fixture rejected
  for a product-equality mismatch;
- `validate_certificates.py` and `RESULT.md`.

The next possible narrow step is a JSON-to-Lean emitter that consumes only this
format and targets the W01 kernel. Do not broaden into relation search unless a
separate manager order explicitly assigns that work.

Manager review at 2026-05-21T18:45:03Z created
`work_orders/P011-W03-json-to-lean-fixture-emitter.yaml`. The order should emit
Lean examples for all three W02 valid fixtures and reject the invalid fixture
before emission. If Lean import path friction appears, the permitted fallback is
a generated Lean file that prepends the W01 kernel text with provenance and then
appends generated examples; the worker should not invent a separate theorem
vocabulary or broaden into a general importer.

P011-W03 completed the fixed bridge. The workstream
`workstreams/P011-W03-json-to-lean-fixture-emitter/` contains:

- `emit_lean_fixtures.py`, a deterministic emitter that calls the W02 validator
  logic before output;
- `generated_w02_fixtures.lean`, a generated Lean file that prepends the W01
  kernel text with provenance and appends examples for the minus-gcd, plus-gcd,
  and direct-product valid fixtures;
- `RESULT.md`, with commands and claim boundaries.

The generated Lean fixture checks locally. The invalid W02 fixture is rejected
before output because its fixture expectation is `reject`. Treat only the Lean
fixture check as proof-carrying evidence; the Python tools are precheck and
generation support.

Manager review 2026-05-21T18:54:11Z closed P011. The route met its success
metric: the reusable Lean kernel checks at least two supplied certificate
families on toy RSA semiprimes, the JSON format has exactly the three fixed
variants, and the generated Lean fixture checks all three valid W02 examples
while the invalid fixture is refused before output. Do not open another P011
solver order unless a future candidate supplies a distinct certificate-kernel
gap. Downstream relation generators may be asked to emit this format, but that
work should live in their own problem folders.
