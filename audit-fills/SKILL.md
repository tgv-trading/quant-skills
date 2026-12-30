---
name: audit-fills
description: Use when reviewing simulated fills against quotes.
---

# Audit Fills

Join on expiry, right, strike and underlying. Use only quotes available at decision plus latency. Check clock offsets, staleness, displayed size and crossed markets. Reprice buys at ask and sells at bid, subtract fees and rerun with adverse slippage. Keep missing observations in the denominator.

## Output

Counts by failure reason, unmatched fraction, original versus repriced net P&L and anonymized exception rows.

## Stop

If timestamps or quote provenance are missing, mark unverifiable. Never infer broker fills.
