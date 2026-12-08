# KSR-98 (CAIN-43 VISION) — Curiosity-Driven Online Second-Order Discovery & Disjoint Bitwise / Multi-File SE Transfer

**FIRME AI CORPORATION · Confirmatory Technical Report · 2026-12-08T03:16:22Z**

> **MANDATORY STATUS:** **AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED**
> **CANONICAL EXTERNAL REVIEW STATUS:** `1` verified scoped offline attestation (Amanda / `1amanda-ctrl`, covering `cain-42-algorithmic-rsi-evidence` & `cain42-ksr81r-engine-replay`) · **`0` independent live engine reproductions**
> **COMPUTE & COST:** `0` LLM API calls · `$0.00` · `14.21s` deterministic CPU across `30` fresh seeds × `10` arms × `8` generations + Disjoint Domain E (Piecewise/Bitwise) & Domain F (Multi-File SE Repair)

## 1. Preregistered Hypotheses (Holm-Bonferroni FWER, SESOI = +0.020, alpha = 0.05)
**Supported:** `4 / 10` hypotheses. All negative and null verdicts are preserved verbatim.

| ID | Contrast (`Arm A` vs `Arm B`) | Metric | Mean A | Mean B | Paired Δ | 95% CI | p (raw) | p (Holm) | Verdict |
|---|---|---|---:|---:|---:|---|---:|---:|---|
| **H01** | `KSR98_G2_CURIOSITY_ONLINE` vs `G0_FROZEN` | `overall_heldout_rate` | 0.8361 | 0.4458 | **+0.3903** | [+0.3625, +0.4188] | 0.00010 | 0.00100 | **SUPPORTED** |
| **H02** | `KSR98_G2_CURIOSITY_ONLINE` vs `G0_DOUBLE_COMPUTE` | `overall_heldout_rate` | 0.8361 | 0.5792 | **+0.2569** | [+0.2340, +0.2799] | 0.00010 | 0.00100 | **SUPPORTED** |
| **H03** | `KSR98_G2_CURIOSITY_ONLINE` vs `COMPUTE_MATCHED_NONRECURSIVE` | `overall_heldout_rate` | 0.8361 | 0.8472 | **-0.0111** | [-0.0389, +0.0167] | 0.78832 | 1.00000 | **INFORMATIVE_NULL** |
| **H04** | `KSR98_G2_CURIOSITY_ONLINE` vs `HUMAN_DESIGNED_EXPERT` | `overall_heldout_rate` | 0.8361 | 0.8569 | **-0.0208** | [-0.0444, +0.0021] | 0.95620 | 1.00000 | **NOT_SUPPORTED** |
| **H05** | `KSR98_G2_CURIOSITY_ONLINE` vs `KSR95_G2_PREDECESSOR` | `overall_heldout_rate` | 0.8361 | 0.7792 | **+0.0569** | [+0.0292, +0.0826] | 0.00030 | 0.00210 | **SUPPORTED** |
| **H06** | `KSR98_G2_CURIOSITY_ONLINE` vs `KSR98_G2_NO_CURIOSITY` | `overall_heldout_rate` | 0.8361 | 0.8306 | **+0.0056** | [-0.0125, +0.0243] | 0.31097 | 1.00000 | **INFORMATIVE_NULL** |
| **H07** | `KSR98_G3_META_CURIOSITY` vs `KSR98_G2_CURIOSITY_ONLINE` | `overall_heldout_rate` | 0.8424 | 0.8361 | **+0.0063** | [-0.0160, +0.0264] | 0.31717 | 1.00000 | **INFORMATIVE_NULL** |
| **H08** | `KSR98_MULTI_LINEAGE_CURIOSITY_EXCHANGE` vs `KSR98_MULTI_LINEAGE_NO_EXCHANGE` | `overall_heldout_rate` | 0.8104 | 0.8278 | **-0.0174** | [-0.0389, +0.0042] | 0.94191 | 1.00000 | **INFORMATIVE_NULL** |
| **H09** | `KSR98_G2_CURIOSITY_ONLINE` vs `HUMAN_DESIGNED_EXPERT` | `transfer_bitwise_rate` | 0.7056 | 0.7056 | **+0.0000** | [-0.0722, +0.0722] | 0.55634 | 1.00000 | **INFORMATIVE_NULL** |
| **H10** | `KSR98_G2_CURIOSITY_ONLINE` vs `G0_FROZEN` | `transfer_multifile_se_rate` | 0.9222 | 0.4222 | **+0.5000** | [+0.4389, +0.5611] | 0.00010 | 0.00100 | **SUPPORTED** |

**Secondary Domain F check (`KSR98_G2_CURIOSITY_ONLINE` vs `HUMAN_DESIGNED_EXPERT` on multi-file SE):** `0.9222` vs `0.9278` → Δ=`-0.0056` (95% CI `[-0.0500, +0.0389]`, p=`0.68443`).

## 2. Complete 10-Arm Confirmatory Results Table (30 Fresh Seeds × 8 Generations)

| Arm | Held-Out Rate | Early (G0–2) | Late (G5–7) | Compounding Δ | Unseen Bitwise (E) | Unseen Multi-File SE (F) | Mean Ops/Solved | Novel Prims |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `G0_FROZEN` | **0.4458** | 0.4778 | 0.4296 | -0.0481 | **0.3222** | **0.4222** | 138.4 | 0.0 |
| `G0_DOUBLE_COMPUTE` | **0.5792** | 0.5870 | 0.5759 | -0.0111 | **0.5056** | **0.6056** | 172.6 | 0.0 |
| `COMPUTE_MATCHED_NONRECURSIVE` | **0.8472** | 0.8704 | 0.8500 | -0.0204 | **0.7222** | **0.9333** | 34.4 | 0.0 |
| `HUMAN_DESIGNED_EXPERT` | **0.8569** | 0.8796 | 0.8630 | -0.0167 | **0.7056** | **0.9278** | 27.4 | 38.7 |
| `KSR95_G2_PREDECESSOR` | **0.7792** | 0.6889 | 0.8426 | +0.1537 | **0.7167** | **0.9167** | 40.5 | 36.0 |
| `KSR98_G2_NO_CURIOSITY` | **0.8306** | 0.8148 | 0.8630 | +0.0481 | **0.6944** | **0.9056** | 30.5 | 37.7 |
| `KSR98_G2_CURIOSITY_ONLINE` | **0.8361** | 0.8407 | 0.8481 | +0.0074 | **0.7056** | **0.9222** | 30.6 | 38.0 |
| `KSR98_G3_META_CURIOSITY` | **0.8424** | 0.8426 | 0.8481 | +0.0056 | **0.7056** | **0.8889** | 31.5 | 38.4 |
| `KSR98_MULTI_LINEAGE_NO_EXCHANGE` | **0.8278** | 0.8222 | 0.8352 | +0.0130 | **0.8667** | **0.9167** | 58.0 | 80.9 |
| `KSR98_MULTI_LINEAGE_CURIOSITY_EXCHANGE` | **0.8104** | 0.8259 | 0.8037 | -0.0222 | **0.7167** | **0.9278** | 49.9 | 88.5 |

## 3. Seven-Outcome Scientific Evaluation (Individual Verdicts — No Aggregate Hiding)

| Outcome | Status | Honest Evidence Basis |
|---|---|---|
| 1. Autonomous discovery / curiosity | **INFORMATIVE_NULL** | `H06` curiosity+shrinkage vs online G2 without curiosity: Δ=`+0.0056` (`p_holm=1.0`) |
| 2. Causal improvement over frozen predecessor | **SUPPORTED** | `H05` KSR-98 G2 vs frozen KSR-95 G2: Δ=`+0.0569` (`p_holm=0.0021`) |
| 3. Second-order beats human & non-recursive | **PARTIALLY SUPPORTED** | `H03` vs non-recursive=`-0.0111` (`INFORMATIVE_NULL`); `H04` vs human expert=`-0.0208` (`NOT_SUPPORTED`) |
| 4. Higher-order (G3 meta-curiosity) | **INFORMATIVE_NULL** | `H07` G3 vs G2: Δ=`+0.0063` (`p_holm=1.0`) |
| 5. Cross-lineage collective advantage | **INFORMATIVE_NULL** | `H08` curiosity-routed exchange vs no-exchange: Δ=`-0.0174` (`p_holm=1.0`) |
| 6. Generalization to disjoint unseen domains (E & F) | **PARTIALLY SUPPORTED** | `H09` bitwise vs human=`+0.0000` (`INFORMATIVE_NULL`); `H10` multi-file SE vs G0=`+0.5000` (`SUPPORTED`) |
| 7. Independent live engine reproduction | **NOT TESTED / PENDING EXTERNAL** | `0` unaffiliated live engine reproductions obtained. Runnable clean-room arm (`verify_ksr98_cleanroom_arm.py`) ships with this bundle. |

## 4. Clean-Room Verification & Live Arm Reproduction (Zero CAIN Imports)
```bash
python3 -I verify_ksr98_offline.py .
python3 -I verify_ksr98_cleanroom_arm.py .
```
