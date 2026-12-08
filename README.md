# KSR-98 (CAIN-43 VISION) — Clean-Room Evidence & Live Arm Reproduction Kit

**Status:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED` · **External Scoped Attestations:** `1` · **External Live Engine Reproductions:** `0`

## 1. Verify Bundle & Recompute Statistics Offline (Zero CAIN Imports)
```bash
python3 -I verify_ksr98_offline.py .
```

## 2. Live Clean-Room Arm Execution (Zero CAIN Imports — Stage 3 / Mission 10)
Independently executes fresh `G0_FROZEN` and `CURIOSITY_EXPLORE` clean-room arms on the disjoint Piecewise/Bitwise & Multi-File SE benchmark and emits an attestation-ready summary:
```bash
python3 -I verify_ksr98_cleanroom_arm.py .
```
