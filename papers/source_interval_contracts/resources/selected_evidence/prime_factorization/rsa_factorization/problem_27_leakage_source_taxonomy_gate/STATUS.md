# Status

Current State: closed by manager review 2026-05-22T04:07:03Z after W01 met the
recorded success metric. No new solver work order is open.

Latest Assessment: `P027-W01-leakage-source-taxonomy-json` produced a
deterministic CPU-local taxonomy checker and JSON report with 40 named
templates from P001, P010, P012, P019, and P020. The report has zero
expected/observed mismatches, represents all seven required taxonomy classes,
and assigns every row an evidence path, recommended baseline, stop rule, and
bounded claim statement. It inherits all 23 P020-W01 rows and preserves P020
rewrite witnesses for them.

Manager audit reran:

- `python3 problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py --self-test`
- `python3 -m json.tool problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json >/dev/null`
- `jq -r '.templates | length, ([.[] | select((.evidence_paths|length)==0 or (.recommended_baseline|length)==0 or (.stop_rule|length)==0 or (.claim_boundary|length)==0)] | length), ([.[] | select(.matches_expected != true)] | length), ([.[] | .taxonomy_class] | unique | join(", "))' problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json`
- `jq -r '[.templates[] | select(.origin_problem=="problem_20" or .origin_problem=="P020")] | length' problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json`
- `jq -r '[.templates[] | select((.origin_problem=="problem_20" or .origin_problem=="P020") and has("p020_rewrite_witness"))] | length' problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy_report.json`

The self-test reported `template_count: 40` and `mismatch_count: 0`. The jq
audit confirmed 40 rows, zero rows missing evidence/baseline/stop-rule/boundary
fields, zero mismatches, all required taxonomy classes present, 23 inherited
P020 rows, and 23 P020 rows with preserved rewrite witnesses.

Claim Boundary: this supports only RSA leakage-source taxonomy and conservative
baseline selection for explicit source models. It does not claim a new
factoring algorithm, ordinary-RSA side-information leakage, Coppersmith
recovery, lattice success, asymptotic speed-up, GNFS relevance, or practical
RSA breakage.

Next Action: none inside problem_27. Let the scheduler/researcher backlog
refill the active slot.

Blocker: none. The route is closed because the success metric is met and the
remaining optional work would be paper packaging or generic source intake
rather than a distinct RSA-factorization solver work order.
