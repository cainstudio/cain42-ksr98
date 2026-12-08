#!/usr/bin/env python3
"""Standalone Zero-Dependency Offline Verifier for KSR-98 (CAIN-43 VISION)."""
from __future__ import annotations

import hashlib
import json
import statistics
import sys
from pathlib import Path


def sha_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sha_file(p: Path) -> str:
    return sha_bytes(p.read_bytes())


def merkle(hashes: list[str]) -> str:
    if not hashes:
        return sha_bytes(b"")
    lvl = list(hashes)
    while len(lvl) > 1:
        if len(lvl) % 2 == 1:
            lvl.append(lvl[-1])
        lvl = [sha_bytes((lvl[i] + lvl[i + 1]).encode()) for i in range(0, len(lvl), 2)]
    return lvl[0]


def main() -> int:
    bdir = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    checks: list[tuple[str, bool, str]] = []

    def check(name: str, ok: bool, detail: str = "") -> None:
        checks.append((name, bool(ok), detail))

    man = json.loads((bdir / "MANIFEST.json").read_text(encoding="utf-8"))
    check("01_manifest_schema", man.get("schema") == "cain42.ksr98.manifest.v1")
    fmap = man.get("files", {})
    check("02_all_file_hashes_and_sizes", all(
        (bdir / k).is_file() and sha_file(bdir / k) == v["sha256"] and (bdir / k).stat().st_size == v["bytes"]
        for k, v in fmap.items()
    ), f"{len(fmap)} files")
    rm = merkle([fmap[k]["sha256"] for k in sorted(fmap)])
    mtxt = (bdir / "MERKLE_ROOT.txt").read_text(encoding="utf-8").strip() if (bdir / "MERKLE_ROOT.txt").is_file() else ""
    check("03_merkle_root_and_txt_match", rm == man.get("merkle_root") and mtxt == rm, rm[:16])

    parsed = dict(ln.split()[::-1] for ln in (bdir / "SHA256SUMS").read_text(encoding="utf-8").splitlines() if len(ln.split()) == 2)
    check("04_sha256sums_match", parsed == {k: v["sha256"] for k, v in fmap.items()})

    leaked = [p.name for p in bdir.rglob("*.py") if not p.name.startswith("verify_ksr98_")]
    check("05_zero_engine_source_in_bundle", len(leaked) == 0, str(leaked))

    pb = (bdir / "KSR98_PREREGISTRATION.json").read_bytes()
    prereg = json.loads(pb.decode("utf-8"))
    freeze = json.loads((bdir / "KSR98_FREEZE.json").read_text(encoding="utf-8"))
    check("06_freeze_binds_prereg", sha_bytes(pb) == freeze.get("preregistration_sha256"))
    check("07_pilot_confirm_disjoint", len(set(prereg["pilot_seeds_excluded"]) & set(prereg["confirmatory_seeds"])) == 0)

    rows = [json.loads(ln) for ln in (bdir / "RAW_RESULTS.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]
    adoc = json.loads((bdir / "KSR98_ANALYSIS.json").read_text(encoding="utf-8"))
    an = adoc["analysis"]
    exp_n = len(prereg["confirmatory_seeds"]) * len(prereg["arms"])
    check("08_raw_row_count_unique", len(rows) == exp_n and len({(int(r["seed"]), r["arm"]) for r in rows}) == exp_n, f"{len(rows)}/{exp_n}")
    check("09_raw_sha256_bound", sha_file(bdir / "RAW_RESULTS.jsonl") == adoc.get("raw_results_sha256"))

    ml_rows = [r for r in rows if r["arm"] == "KSR98_MULTI_LINEAGE_CURIOSITY_EXCHANGE"]
    check("10_governed_shared_memory_chains_verified", len(ml_rows) == len(prereg["confirmatory_seeds"]) and all(r.get("shared_chain_verified") is True for r in ml_rows))

    by_arm: dict[str, dict[int, dict]] = {}
    for r in rows:
        by_arm.setdefault(r["arm"], {})[int(r["seed"])] = r
    seeds = sorted(prereg["confirmatory_seeds"])

    arms_ok = all(
        abs(round(statistics.fmean(by_arm[a][s]["overall_heldout_rate"] for s in seeds), 5) - an["arm_summary"][a]["overall_heldout_rate"]) <= 1e-5
        and abs(round(statistics.fmean(by_arm[a][s]["transfer_bitwise_rate"] for s in seeds), 5) - an["arm_summary"][a]["transfer_bitwise_rate"]) <= 1e-5
        and abs(round(statistics.fmean(by_arm[a][s]["transfer_multifile_se_rate"] for s in seeds), 5) - an["arm_summary"][a]["transfer_multifile_se_rate"]) <= 1e-5
        for a in prereg["arms"]
    )
    check("11_all_10_arm_means_recomputed", arms_ok)

    hyps_ok = True
    for h in an["hypotheses"]:
        d = round(statistics.fmean(by_arm[h["arm_a"]][s][h["metric"]] - by_arm[h["arm_b"]][s][h["metric"]] for s in seeds), 5)
        if abs(d - h["stats"]["mean_delta"]) > 1e-5:
            hyps_ok = False
            break
    check("12_all_10_hypothesis_deltas_recomputed", hyps_ok)

    max_1x = prereg["generations"] * 6 * prereg["budget_per_task_base_eval_ops"]
    check("13_compute_budget_honored", all(
        r["total_eval_ops"] <= max_1x * (2 if r["arm"] == "G0_DOUBLE_COMPUTE" else 1) + 200 for r in rows
    ))
    check("14_honest_external_repro_count", adoc.get("external_live_engine_reproductions") == 0 and adoc.get("external_scoped_attestations") == 1)
    check("15_cleanroom_arm_script_present", (bdir / "verify_ksr98_cleanroom_arm.py").is_file())

    passed = sum(1 for _, ok, _ in checks if ok)
    for n, ok, det in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {n}" + (f" ({det})" if det else ""))
    print(f"KSR-98 OFFLINE VERIFICATION: {passed}/{len(checks)} checks passed")
    return 0 if passed == len(checks) else 1


if __name__ == "__main__":
    sys.exit(main())
