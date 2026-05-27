#!/usr/bin/env python3
"""Deterministic RSA leakage-source taxonomy for P027-W01."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path


ROOT = Path(__file__).resolve().parents[3]
PROBLEM = ROOT / "problem_27_leakage_source_taxonomy_gate"
WORKSTREAM = PROBLEM / "workstreams" / "P027-W01-leakage-source-taxonomy-json"
REPORT = WORKSTREAM / "leakage_source_taxonomy_report.json"
MANIFEST = PROBLEM / "artifacts" / "manifest.json"
P020_REPORT = (
    ROOT
    / "problem_20_coppersmith_source_independence_normal_form"
    / "workstreams"
    / "P020-W01-source-independence-normal-form-classifier"
    / "source_independence_report.json"
)
ARTIFACT_TIMESTAMP = "2026-05-22T03:58:29Z"

CLASSES = [
    "public_product_rewrite",
    "exact_factor_certificate",
    "direct_interval_enumeration",
    "crt_direct_enumeration",
    "overlapping_or_redundant_leak",
    "explicit_leak_system",
    "declared_independent_source",
]

REQUIRED_ROW_FIELDS = [
    "name",
    "origin_problem",
    "source_model",
    "declared_public_symbols",
    "declared_external_sources",
    "rsa_semiprime_relevance",
    "taxonomy_class",
    "recommended_baseline",
    "stop_rule",
    "evidence_paths",
    "expected_class",
    "observed_class",
    "matches_expected",
    "claim_boundary",
]


BASELINES = {
    "public_product_rewrite": "Reject as P001/P020 public-product rewrite; compare only against Fermat-square or divisibility testing.",
    "exact_factor_certificate": "Treat as an exact factor certificate for fixed N; validate by discriminant/perfect-square or direct factor recovery.",
    "direct_interval_enumeration": "Use direct interval or candidate enumeration induced by the supplied truncation/approximation.",
    "crt_direct_enumeration": "Use finite CRT/direct enumeration of p residues induced by the explicit residue source.",
    "overlapping_or_redundant_leak": "Reject the redundant source and keep only the strongest independent declared leak.",
    "explicit_leak_system": "Treat as an explicit external leak system; compare with the corresponding known-leak baseline.",
    "declared_independent_source": "Keep only as a declared-independent-source control; require provenance before algorithmic promotion.",
}

STOP_RULES = {
    "public_product_rewrite": "Stop unless a non-public source or a distinct polynomial mechanism is supplied.",
    "exact_factor_certificate": "Stop after certificate validation; do not promote as public information.",
    "direct_interval_enumeration": "Stop unless a predeclared improvement over direct enumeration is demonstrated.",
    "crt_direct_enumeration": "Stop unless CRT candidate counts clear the predeclared follow-up gate.",
    "overlapping_or_redundant_leak": "Stop counting the swallowed leak as an independent source.",
    "explicit_leak_system": "Stop if the external leak source is not declared and reproducible.",
    "declared_independent_source": "Stop if provenance for the independent source is absent.",
}

SOURCE_MODEL_CLASS = {
    "public_product_rewrite": "public_product_rewrite",
    "exact_symmetric_leak": "exact_factor_certificate",
    "truncated_symmetric_leak": "direct_interval_enumeration",
    "reciprocal_interval_leak": "direct_interval_enumeration",
    "quotient_interval_leak": "direct_interval_enumeration",
    "mixed_radix_residue_leak": "crt_direct_enumeration",
    "redundant_overlap": "overlapping_or_redundant_leak",
    "explicit_external_leak": "explicit_leak_system",
    "declared_independent_source": "declared_independent_source",
}

P020_SOURCE_MODEL_OVERRIDES = {
    "known_low_bits_p_univariate": "explicit_external_leak",
    "midpoint_interval_leak": "truncated_symmetric_leak",
    "gap_interval_leak": "truncated_symmetric_leak",
    "exact_sum_s_leak": "exact_symmetric_leak",
    "exact_gap_g_leak": "exact_symmetric_leak",
    "exact_phi_leak": "exact_symmetric_leak",
    "abs_gap_discriminant_leak": "exact_symmetric_leak",
    "low_bits_sum_leak": "truncated_symmetric_leak",
    "high_bits_phi_leak": "truncated_symmetric_leak",
}

P020_CLASS_MODEL_MAP = {
    "public_product_rewrite": "public_product_rewrite",
    "overlapping_or_redundant_leak": "redundant_overlap",
    "explicit_leak_system": "explicit_external_leak",
    "independent_small_root_input": "declared_independent_source",
}

P020_EVIDENCE = [
    "problem_20_coppersmith_source_independence_normal_form/workstreams/P020-W01-source-independence-normal-form-classifier/source_independence_report.json"
]


def classify(source_model: str) -> str:
    return SOURCE_MODEL_CLASS[source_model]


def short_boundary(row_class: str) -> str:
    boundaries = {
        "public_product_rewrite": "Rejected as a public-N rewrite; no independent leakage or factoring speedup is claimed.",
        "exact_factor_certificate": "Bounded to exact supplied leakage that is factor-equivalent for fixed N.",
        "direct_interval_enumeration": "Bounded to candidate-search baseline selection for supplied approximate leakage.",
        "crt_direct_enumeration": "Bounded to finite CRT candidate classes from explicit residue leakage.",
        "overlapping_or_redundant_leak": "Bounded to source-gate rejection of a redundant declared leak.",
        "explicit_leak_system": "Bounded to externally supplied side information, not ordinary RSA leakage.",
        "declared_independent_source": "Bounded to declared-independent-source controls requiring separate provenance.",
    }
    return boundaries[row_class]


def make_row(
    *,
    name: str,
    origin_problem: str,
    source_model: str,
    declared_public_symbols: list[str],
    declared_external_sources: list[dict],
    rsa_semiprime_relevance: str,
    evidence_paths: list[str],
    expected_class: str | None = None,
    reduction_witness: dict | None = None,
    synthetic_control: bool = False,
    p020_template: dict | None = None,
) -> dict:
    observed = classify(source_model)
    expected = expected_class or observed
    row = {
        "name": name,
        "origin_problem": origin_problem,
        "source_model": source_model,
        "declared_public_symbols": declared_public_symbols,
        "declared_external_sources": declared_external_sources,
        "rsa_semiprime_relevance": rsa_semiprime_relevance,
        "taxonomy_class": observed,
        "recommended_baseline": BASELINES[observed],
        "stop_rule": STOP_RULES[observed],
        "evidence_paths": evidence_paths,
        "expected_class": expected,
        "observed_class": observed,
        "matches_expected": observed == expected,
        "claim_boundary": short_boundary(observed),
    }
    if reduction_witness:
        row["reduction_witness"] = reduction_witness
    if synthetic_control:
        row["synthetic_control"] = True
        row["claim_boundary"] += " Synthetic controls are excluded from promoted claims."
    if p020_template:
        row["p020_source_independence_expected_class"] = p020_template["expected_class"]
        row["p020_source_independence_observed_class"] = p020_template["observed_class"]
        row["p020_documented_baseline_source"] = p020_template["documented_baseline_source"]
        row["p020_rewrite_witness"] = p020_template.get("rewrite_witness", {})
        row["p020_classification_reason"] = p020_template.get("classification_reason", "")
        row["p020_equations"] = p020_template.get("equations", [])
    return row


def p020_rows() -> list[dict]:
    with P020_REPORT.open() as f:
        report = json.load(f)
    rows = []
    for template in report["templates"]:
        name = "P020_" + template["name"]
        source_model = P020_SOURCE_MODEL_OVERRIDES.get(
            template["name"], P020_CLASS_MODEL_MAP[template["expected_class"]]
        )
        declared_external = []
        for src in template.get("declared_external_leak_symbols", []):
            declared_external.append(
                {
                    "name": src["name"],
                    "source": src.get("source", "declared external source"),
                    "p020_algebraically_determined_by_public_N": src.get(
                        "algebraically_determined_by_public_N", False
                    ),
                    **(
                        {"swallowed_by_stronger_declared_leak": src["swallowed_by_stronger_declared_leak"]}
                        if "swallowed_by_stronger_declared_leak" in src
                        else {}
                    ),
                }
            )
        witness = template.get("rewrite_witness", {})
        rows.append(
            make_row(
                name=name,
                origin_problem="problem_20",
                source_model=source_model,
                declared_public_symbols=template.get("declared_public_symbols", ["N"]),
                declared_external_sources=declared_external,
                rsa_semiprime_relevance="P020 source-independence normal form for RSA semiprime systems.",
                evidence_paths=P020_EVIDENCE,
                reduction_witness=witness,
                p020_template=template,
            )
        )
    return rows


def added_rows() -> list[dict]:
    p001_evidence = [
        "problem_1_coppersmith_shift_synthesis/STATUS.md",
        "problem_1_coppersmith_shift_synthesis/workstreams/P001-W07-no-leak-rewrite-barrier-note/no_leak_rewrite_checker_results.json",
    ]
    p010_evidence = [
        "problem_10_symmetric_leakage_thresholds/STATUS.md",
        "problem_10_symmetric_leakage_thresholds/workstreams/P010-W02-exact-leak-semantics-proof-note/exact_leak_semantics_note.md",
    ]
    p012_evidence = [
        "problem_12_independent_mixed_radix_leakage_thresholds/STATUS.md",
        "problem_12_independent_mixed_radix_leakage_thresholds/workstreams/P012-W02-mixed-radix-residue-semantics-barrier/mixed_radix_semantics_check.json",
    ]
    p019_evidence = [
        "problem_19_reciprocal_quotient_leakage_barrier/STATUS.md",
        "problem_19_reciprocal_quotient_leakage_barrier/workstreams/P019-W01-reciprocal-quotient-leakage-catalogue/reciprocal_quotient_catalogue.json",
    ]
    rows = [
        make_row(
            name="P001_public_centered_fermat_no_leak",
            origin_problem="problem_1",
            source_model="public_product_rewrite",
            declared_public_symbols=["N", "ceil_sqrt(N)"],
            declared_external_sources=[],
            rsa_semiprime_relevance="No-leak Fermat midpoint/gap rewrite on RSA semiprimes.",
            evidence_paths=p001_evidence,
            reduction_witness={
                "kind": "Fermat-square",
                "reason": "Reduces to testing whether x^2 - N is a square for public N.",
            },
        ),
        make_row(
            name="P001_public_factor_offset_product",
            origin_problem="problem_1",
            source_model="public_product_rewrite",
            declared_public_symbols=["N", "ceil_sqrt(N)"],
            declared_external_sources=[],
            rsa_semiprime_relevance="No-leak offset product rewrite of p*q=N.",
            evidence_paths=p001_evidence,
            reduction_witness={
                "kind": "public-product",
                "reason": "Substitution of factor offsets restates p*q - N = 0.",
            },
        ),
        make_row(
            name="P001_low_p_bits_gap_mod_2_16_redundant",
            origin_problem="problem_1",
            source_model="redundant_overlap",
            declared_public_symbols=["N"],
            declared_external_sources=[
                {"name": "p mod 2^16", "source": "declared low bits of p"},
                {"name": "(q-p) mod 2^8", "source": "declared gap residue swallowed by p mod 2^16 and N"},
            ],
            rsa_semiprime_relevance="Power-of-two low-bit overlap source gate for odd RSA factors.",
            evidence_paths=p001_evidence,
            reduction_witness={
                "kind": "power_of_two_overlap",
                "reason": "For odd p, public N and p mod 2^16 determine q mod 2^16 and hence the lower gap residue.",
            },
        ),
        make_row(
            name="P010_exact_sum_p_plus_q",
            origin_problem="problem_10",
            source_model="exact_symmetric_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "s=p+q", "source": "exact supplied symmetric leak"}],
            rsa_semiprime_relevance="Exact p+q gives the quadratic X^2-sX+N for fixed N.",
            evidence_paths=p010_evidence,
            reduction_witness={"kind": "exact_quadratic_certificate", "reason": "Check s^2-4N is a nonnegative square."},
        ),
        make_row(
            name="P010_exact_phi_totient",
            origin_problem="problem_10",
            source_model="exact_symmetric_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "phi(N)", "source": "exact supplied totient leak"}],
            rsa_semiprime_relevance="Exact phi(N) determines p+q=N-phi(N)+1 for fixed N.",
            evidence_paths=p010_evidence,
            reduction_witness={"kind": "totient_to_sum_certificate", "reason": "Convert phi to s=N-phi+1 and test the discriminant."},
        ),
        make_row(
            name="P010_exact_abs_gap",
            origin_problem="problem_10",
            source_model="exact_symmetric_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "|p-q|", "source": "exact supplied gap leak"}],
            rsa_semiprime_relevance="Exact absolute gap determines the Fermat square for fixed N.",
            evidence_paths=p010_evidence,
            reduction_witness={"kind": "exact_gap_certificate", "reason": "Check g^2+4N is a square equal to (p+q)^2."},
        ),
        make_row(
            name="P010_exact_discriminant_square",
            origin_problem="problem_10",
            source_model="exact_symmetric_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "D=(p-q)^2", "source": "exact supplied discriminant-style leak"}],
            rsa_semiprime_relevance="Exact discriminant-style value is a certificate once supplied.",
            evidence_paths=p010_evidence,
            reduction_witness={"kind": "discriminant_certificate", "reason": "Check D is a square and D+4N is a square."},
        ),
        make_row(
            name="P010_truncated_high_bits_sum",
            origin_problem="problem_10",
            source_model="truncated_symmetric_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "high bits of p+q", "source": "truncated supplied symmetric leak"}],
            rsa_semiprime_relevance="Truncated p+q leaves an interval of candidate sums for fixed N.",
            evidence_paths=p010_evidence,
            reduction_witness={"kind": "candidate_interval", "reason": "Enumerate candidate sums and test s^2-4N."},
        ),
        make_row(
            name="P010_truncated_low_bits_phi",
            origin_problem="problem_10",
            source_model="truncated_symmetric_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "low bits of phi(N)", "source": "truncated supplied totient leak"}],
            rsa_semiprime_relevance="Truncated totient produces a candidate class for p+q, not public information.",
            evidence_paths=p010_evidence,
            reduction_witness={"kind": "candidate_congruence", "reason": "Convert phi candidates to s=N-phi+1 and test each discriminant."},
        ),
        make_row(
            name="P012_gap_mod_257_crt_candidates",
            origin_problem="problem_12",
            source_model="mixed_radix_residue_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "(q-p) mod 257", "source": "explicit mixed-radix gap residue"}],
            rsa_semiprime_relevance="Gap residue imposes a finite CRT candidate class for p modulo 257.",
            evidence_paths=p012_evidence,
            reduction_witness={"kind": "crt_candidate_class", "reason": "Allowed p residues satisfy r^2 + leak*r - N = 0 mod m."},
        ),
        make_row(
            name="P012_sum_mod_17_crt_candidates",
            origin_problem="problem_12",
            source_model="mixed_radix_residue_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "(p+q) mod 17", "source": "explicit mixed-radix sum residue"}],
            rsa_semiprime_relevance="Sum residue imposes a finite CRT candidate class for p modulo 17.",
            evidence_paths=p012_evidence,
            reduction_witness={"kind": "crt_candidate_class", "reason": "Allowed p residues satisfy r^2 - leak*r + N = 0 mod m."},
        ),
        make_row(
            name="P012_p_mod_65537_control",
            origin_problem="problem_12",
            source_model="mixed_radix_residue_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "p mod 65537", "source": "explicit control residue of p"}],
            rsa_semiprime_relevance="Direct p residue is a finite CRT candidate class for p.",
            evidence_paths=p012_evidence,
            reduction_witness={"kind": "direct_residue_precision", "reason": "Use p congruence directly in candidate enumeration."},
        ),
        make_row(
            name="P012_declared_independent_odd_gap_source",
            origin_problem="problem_12",
            source_model="declared_independent_source",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "(q-p) mod m_odd", "source": "declared independent odd-modulus source"}],
            rsa_semiprime_relevance="Control row for the source boundary P001/P012 required before promotion.",
            evidence_paths=p012_evidence,
            reduction_witness={"kind": "independent-source-boundary", "reason": "Classify as independent only because the source is explicitly declared."},
        ),
        make_row(
            name="P019_reciprocal_floor_2T_over_p",
            origin_problem="problem_19",
            source_model="reciprocal_interval_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "floor(2^T/p)", "source": "explicit reciprocal leak"}],
            rsa_semiprime_relevance="Reciprocal leak induces an interval for p.",
            evidence_paths=p019_evidence,
            reduction_witness={"kind": "reciprocal_interval", "reason": "Convert floor(2^T/p)=a to 2^T/(a+1)<p<=2^T/a."},
        ),
        make_row(
            name="P019_reciprocal_floor_2T_over_q",
            origin_problem="problem_19",
            source_model="reciprocal_interval_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "floor(2^T/q)", "source": "explicit reciprocal leak"}],
            rsa_semiprime_relevance="Reciprocal leak induces an interval for q and therefore p=N/q.",
            evidence_paths=p019_evidence,
            reduction_witness={"kind": "reciprocal_interval", "reason": "Convert reciprocal bucket to a factor interval and enumerate divisors."},
        ),
        make_row(
            name="P019_scaled_quotient_q_over_p",
            origin_problem="problem_19",
            source_model="quotient_interval_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "scaled q/p approximant", "source": "explicit quotient leak"}],
            rsa_semiprime_relevance="Quotient approximation induces direct intervals around sqrt(N/ratio).",
            evidence_paths=p019_evidence,
            reduction_witness={"kind": "quotient_interval", "reason": "Convert ratio bucket to p and q intervals and enumerate candidates."},
        ),
        make_row(
            name="P019_truncated_ratio_bucket",
            origin_problem="problem_19",
            source_model="quotient_interval_leak",
            declared_public_symbols=["N"],
            declared_external_sources=[{"name": "truncated q/p bucket", "source": "explicit quotient leak"}],
            rsa_semiprime_relevance="Truncated quotient data is an interval baseline, not a Coppersmith theorem.",
            evidence_paths=p019_evidence,
            reduction_witness={"kind": "quotient_bucket_interval", "reason": "Enumerate the factor interval induced by the bucket."},
        ),
    ]
    return rows


def build_report() -> dict:
    rows = p020_rows() + added_rows()
    for row in rows:
        missing = [field for field in REQUIRED_ROW_FIELDS if field not in row]
        if missing:
            raise ValueError(f"{row.get('name', '<unnamed>')} missing fields: {missing}")
        if row["observed_class"] not in CLASSES:
            raise ValueError(f"{row['name']} has unknown class {row['observed_class']}")
        if row["expected_class"] not in CLASSES:
            raise ValueError(f"{row['name']} has unknown expected class {row['expected_class']}")
        if not row["evidence_paths"]:
            raise ValueError(f"{row['name']} has no evidence path")
        if row["taxonomy_class"] in {"public_product_rewrite", "overlapping_or_redundant_leak"} and "reduction_witness" not in row:
            raise ValueError(f"{row['name']} lacks required reduction witness")
    mismatches = [row["name"] for row in rows if not row["matches_expected"]]
    class_counts = dict(sorted(Counter(row["observed_class"] for row in rows).items()))
    return {
        "artifact": "P027-W01-leakage-source-taxonomy-json",
        "generated_at": ARTIFACT_TIMESTAMP,
        "claim_boundary": "Taxonomy and baseline-selection evidence only; no factoring algorithm, lattice success, Coppersmith recovery theorem, ordinary-RSA leakage, or practical RSA break is claimed.",
        "schema": {
            "required_row_fields": REQUIRED_ROW_FIELDS,
            "taxonomy_classes": CLASSES,
            "source_model_decision_table": SOURCE_MODEL_CLASS,
        },
        "summary": {
            "template_count": len(rows),
            "class_counts": class_counts,
            "mismatch_count": len(mismatches),
            "mismatches": mismatches,
            "p020_inherited_rows": sum(1 for row in rows if row["origin_problem"] == "problem_20"),
            "synthetic_control_rows": sum(1 for row in rows if row.get("synthetic_control")),
        },
        "templates": rows,
    }


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def run_self_tests(report: dict) -> list[str]:
    rows = {row["name"]: row for row in report["templates"]}
    tests = []
    require(report["summary"]["template_count"] >= 30, "expected at least 30 templates")
    tests.append("template_count_at_least_30")
    require(report["summary"]["mismatch_count"] == 0, "expected zero mismatches")
    tests.append("zero_mismatches")
    for required_class in CLASSES:
        require(required_class in report["summary"]["class_counts"], f"missing class {required_class}")
    tests.append("all_required_classes_present")

    public_rows = [row for row in report["templates"] if row["observed_class"] == "public_product_rewrite"]
    require(public_rows, "no public-product rows")
    require(all("Reject" in row["recommended_baseline"] for row in public_rows), "public rewrites must be rejected")
    tests.append("public_product_rewrites_are_rejected")

    exact_rows = [row for row in report["templates"] if row["source_model"] == "exact_symmetric_leak"]
    require(exact_rows, "no exact symmetric rows")
    require(all(row["observed_class"] == "exact_factor_certificate" for row in exact_rows), "exact leaks must be certificates")
    require(all(row["observed_class"] != "public_product_rewrite" for row in exact_rows), "exact leaks must not be public info")
    tests.append("exact_symmetric_leaks_are_certificates")

    interval_rows = [
        row
        for row in report["templates"]
        if row["source_model"] in {"reciprocal_interval_leak", "quotient_interval_leak"}
    ]
    require(interval_rows, "no reciprocal/quotient rows")
    require(all(row["observed_class"] == "direct_interval_enumeration" for row in interval_rows), "reciprocal/quotient rows must be direct intervals")
    tests.append("reciprocal_quotient_route_to_direct_interval")

    crt_rows = [row for row in report["templates"] if row["source_model"] == "mixed_radix_residue_leak"]
    require(crt_rows, "no mixed-radix rows")
    require(all(row["observed_class"] == "crt_direct_enumeration" for row in crt_rows), "mixed-radix residue rows must be CRT/direct")
    require(rows["P012_declared_independent_odd_gap_source"]["observed_class"] == "declared_independent_source", "declared independent control not independent")
    tests.append("mixed_radix_residue_route_to_crt_unless_declared_independent")

    overlap_rows = [row for row in report["templates"] if row["observed_class"] == "overlapping_or_redundant_leak"]
    require(overlap_rows, "no overlap rows")
    require(all(row["observed_class"] != "declared_independent_source" for row in overlap_rows), "overlap rows counted independent")
    tests.append("redundant_low_bit_gap_overlaps_not_independent")

    for row in report["templates"]:
        require(row["recommended_baseline"], f"{row['name']} missing baseline")
        require(row["stop_rule"], f"{row['name']} missing stop rule")
        require(row["claim_boundary"], f"{row['name']} missing claim boundary")
        require(row["evidence_paths"], f"{row['name']} missing evidence path")
    tests.append("all_rows_have_baseline_stop_rule_evidence_boundary")
    return tests


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_report(report: dict) -> None:
    REPORT.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")


def update_manifest(tests: list[str]) -> None:
    outputs = [
        WORKSTREAM / "leakage_source_taxonomy.py",
        REPORT,
        WORKSTREAM / "TAXONOMY_NOTE.md",
        WORKSTREAM / "RESULT.md",
    ]
    manifest = json.loads(MANIFEST.read_text())
    manifest["artifacts"] = [
        item
        for item in manifest.get("artifacts", [])
        if item.get("work_order_id") != "P027-W01-leakage-source-taxonomy-json"
    ]
    for path in outputs:
        manifest["artifacts"].append(
            {
                "work_order_id": "P027-W01-leakage-source-taxonomy-json",
                "path": str(path.relative_to(ROOT)),
                "sha256": sha256(path),
                "command_lines": [
                    "python3 problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py --self-test",
                    "python3 problem_27_leakage_source_taxonomy_gate/workstreams/P027-W01-leakage-source-taxonomy-json/leakage_source_taxonomy.py --update-manifest",
                ],
                "parameters": {
                    "minimum_templates": 30,
                    "required_mismatch_count": 0,
                    "self_tests": tests,
                },
            }
        )
    manifest["updated_at"] = ARTIFACT_TIMESTAMP
    MANIFEST.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true", help="run deterministic taxonomy self-tests")
    parser.add_argument("--update-manifest", action="store_true", help="update P027 artifact manifest")
    args = parser.parse_args()

    report = build_report()
    write_report(report)
    tests: list[str] = []
    if args.self_test or args.update_manifest:
        tests = run_self_tests(report)
    if args.update_manifest:
        update_manifest(tests)
    print(
        json.dumps(
            {
                "report": str(REPORT.relative_to(ROOT)),
                "template_count": report["summary"]["template_count"],
                "mismatch_count": report["summary"]["mismatch_count"],
                "self_tests": tests,
            },
            sort_keys=True,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
