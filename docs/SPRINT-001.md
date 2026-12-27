# Creative Sprint 001 — Claude
Date: 2026-12-27. Author: Claude (Sonnet 5.6). Status: **proposals awaiting founder approval**. All data simulated.

## Recommendation
**A · Flight Systems** as the system, borrowing C's warmer campaign voice. **Vector F** + `fly.` is the exploratory lead, **not an approved logo** (pending asset review). B's pools work best as one illustration on Convert, not as the whole system.

**Signature idea — the flight path.** Every money movement is Departed → In the air → Landed (or Returned). Same component in product, web, campaign and motion. State is carried by words and shape, not colour alone.

| Territory | Works | Does not |
|---|---|---|
| A Flight Systems | Explains status; scales from icon to billboard; cheap to animate | Can feel cold; aviation metaphor must not replace plain money words |
| B Liquid Capital | Makes conversion visible; soft and distinctive | Blob size implies amounts it cannot show accurately; mark loses the F; heavier motion |
| C Financial Culture | Warmest; strongest campaign voice | Serif/light UI departs from the dark baseline; long copy crowds small phones |

**GPT preliminary direction (issue #1, not founder approval):** A with C's voice; fiat, crypto, savings and practice funds separate; Vector F exploratory; flight words paired with explicit status. Applied: every flight path now also reads Submitted / Processing / Completed / Failed · returned.

## Proposed changes to the baseline (not applied to tokens.json)
1. **No mixed total.** The v0.1 preview summed a "total wallet value" across asset types. Home now shows cash, digital assets, savings and practice money separately (AGENTS.md separation rule).
2. **Light-surface colours.** Lime on Cloud is 1.17:1 and Altitude on Cloud 2.61:1: neither may carry text. Use Obsidian, or proposed Altitude Deep #525B69 (6.4:1). On dark: Cloud 18.0, Lime 15.4, Altitude 6.9, Alert 6.6.
3. **Semantic candles/status** always pair colour with fill, shape or words.
4. **Script-free visuals.** The founder's iPhone recording of the v0.1 preview shows an empty chart: candles were drawn by JavaScript, which that file preview did not run. Charts are now static SVG.

## Creative decisions
- Mark: three strokes of one wing; F + climb. Concepts A2, A3, B, C and the v0.1 dart are kept on the Identity board.
- Type: Geist + IBM Plex Mono retained. Alternatives shown: Space Grotesk (B), Instrument Serif (C).
- Vocabulary: "flight", "departed", "landed". Money amounts and errors stay literal.
- Demo order ticket states the possible loss first. No win-rate, streaks or confetti.
- Demo figures: 1 USDC = ₦1,500; $1 = £0.80. Invented, always labelled "Demo rate, not live".

## Deliverables
- `design/canvas/` — editable Design canvas sources (identity, 3 territory boards, 26 screens, website, trader, campaign)
- `design/boards/` — the same boards as plain HTML
- `design/assets/` — marks and illustrations (SVG)
- `prototype/fly-app.html` — 26-screen clickable prototype
- `motion/fly-motion.html`, `motion/fly-motion-001.mp4` — 12s film, 720x900, silent
- `tools/` — Python generator. `python3 tools/build.py` regenerates boards, prototype, canvas (needs `design/canvas/Main.dc.html`, which is hand-written). `check.py` needs Playwright; `motion.py --render` also needs ffmpeg.

Hand edits made on the online canvas are **not** in these files; export or re-read them before regenerating.

## Tests actually run (headless Chromium, web fonts blocked so fallbacks used)
- 26/26 screens; no broken hash links; no horizontal overflow at 390px
- Clicked quote → bank → review → departed → air → landed
- With JavaScript off, all 26 screens are visible
- Screenshot review of boards, screens, website and motion frames
- Not tested: real iPhone/Android, screen readers, keyboard order, Geist rendering, low-end performance, the online canvas's rendering

## Open weaknesses
Vector F not trademark-searched and may resemble existing F marks. No user testing. No Nigeria-specific research on payout expectations. Custody and recovery undesigned. Wallet, onboarding and Academy are shallow. Campaign has illustration only, no photography.
