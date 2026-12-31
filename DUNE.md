# DUNE Contract — Mid-Atlantic M&A Digest

## Hard Invariants (Mechanical Gate)
- Never invent URLs or EBITDA figures; every claim must map to a retrieved record ID.
- Separate `confirmed_deals` from `sourcing_candidates` (inferred/unverified EBITDA).
- No conversational filler, no code comments in generated scripts, no ungrounded prose.

## Two-Stage Pipeline
1. Use Antigravity in VS Code to research candidate deals/companies and source URLs. Write the draft to `generated/digests/YYYY-MM-DD.json` using the `output.schema.json` shape. Treat retrieved evidence as source material; do not promote inferred EBITDA to verified.
2. Run `python3 validate.py generated/digests/YYYY-MM-DD.json`. Only after it passes, run `python3 render.py generated/digests/YYYY-MM-DD.json` to write the matching Markdown newsletter. The renderer repeats validation before writing, so invalid drafts cannot produce a newsletter.

## Routing & Buckets
- Region: Mid-Atlantic (incl. PA, NJ, DE, MD, VA, DC, NY).
- Target floor: $10M+ trailing EBITDA (explicitly tag inferred estimates).
- Output target: `generated/digests/YYYY-MM-DD.json` + `generated/digests/YYYY-MM-DD.md`.

## Sourcing Signals ("Forgotten" Pre-Acquisition Candidates)
- Flag founder-owned or aging-sponsor assets with indirect $10M+ EBITDA proxies (headcount, facility footprint, government/industrial contracts, recurring B2B footprint).
- Set `ebitda_verified: false` on every inferred estimate and log confidence (`0.0–1.0`).

## Verification Loop
- Run schema validation (`output.schema.json`) + link/domain gate before publishing.
- Quarantine failed records to `generated/quarantine/` with `source_url` and `reason` instead of silently dropping them.
