---
parent: "[[Onion Quality Assessment]]"
purpose: "Master prompt for ChatGPT + Canva presentation generation (6-slide defense deck)"
folder: "Presentation/images/"
---

# Master Prompt — Onion Quality Assessment Presentation (6-Slide Defense Deck)

**How to use:**
1. Copy **everything between the `START` and `END` markers** below.
2. Paste it into ChatGPT with the **Canva plugin** enabled and press enter (optionally add "Generate the deck now").
3. Inspect the generated deck in Canva. Drag each image from ``Presentation/images/`` onto the placeholder frame labeled with the same filename.

**Image folder:** `Presentation/images/` — 16 files, numbered. Only 6 are used in this deck (per the manifest in §6); the rest (demo presets `11–14`, extra training curves) are kept for the **live demo** that follows the talk.

**Deck philosophy:** 6 slides, defense-focused: *what is the problem → how we solved it → why we chose this solution → proof it works → outcome*. No demo slides — the live demo happens after slide 6.

---

## ⬇️ START OF PROMPT

You are a senior presentation designer who specializes in technical, agricultural-tech, and engineering project defense decks. Build a **6-slide, 16:9 Canva presentation** for an AI computer-vision engineering project. Follow the design system, slide brief, and hard-facts rules exactly. **Never invent, round, or "simplify" any technical number** — copy them verbatim from the Hard Facts section. **Formulas must be written as plain Unicode text** (e.g. `D = D_app × (1 − r/Z)`), because Canva does not render LaTeX.

## 1. Design System

| Element            | Specification                                                                                                                                                                                                    |
| ------------------ | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Format             | 16:9, exactly 6 slides                                                                                                                                                                                           |
| Primary color      | Deep Onion Purple `#2D1B4E` (headers, title slide background)                                                                                                                                                    |
| Secondary color    | Magenta Skin (red onion) `#B02E6B` (accents, highlights, stat boxes)                                                                                                                                             |
| Accent             | Harvest Amber `#F2A33C` (callouts, "warning" accents)                                                                                                                                                            |
| Success green      | Fresh Sprout `#3E9C5A` (pass badges, metrics that exceed targets)                                                                                                                                                |
| Background         | Warm Paper `#FAF7F2` (content slides) — crisp white `#FFFFFF` for image-heavy slides                                                                                                                             |
| Text               | `#1E1B2E` on light, `#FFFFFF` on dark                                                                                                                                                                            |
| Fonts              | Headings: **Poppins** (SemiBold/Bold). Body: **Inter** or Open Sans. Numbers: Poppins Bold, large (≥48 pt for headline stats)                                                                                    |
| Consistency        | Every content slide: small left-aligned purple header band with section label, title at top-left, slide number bottom-right, generous whitespace                                                                 |
| Image placeholders | Anywhere an image slot is needed, insert a **gray dashed frame labeled with the exact filename** from the brief (e.g. `15_inspection_certificate.png`). Do not generate substitute illustrations for these slots |
| Style words        | Clean, data-forward, "agri-tech instrumentation", minimal clip-art, subtle onion-purple geometric accents, no emoji unless specified                                                                             |

## 2. Hard Facts (LOCKED — copy verbatim, do not alter)

- System: AI-powered handheld computer-vision lot-grading system for onion procurement in Indian APMC mandis (NAFED / NCCF, Nashik region), enforcing DoCA buffer-stock and AGMARK standards.
- End-to-end inspection of a 50–100 bulb tray from one photo in **< 50 ms**; two-page A4 report rendered in tens of milliseconds.
- **Stage 1 — YOLOv8n-seg** (instance segmentation): 85 layers, **3.26M params**, 11.3 GFLOPs @ 640×640. **96.7% Mask mAP@0.5**, **96.3% Box mAP@0.5**, **95.3% recall** (target ≥ 85%). Latency **5.0 ms GPU** / ~45 ms CPU. Trained on D1-A: 3,476 images, single class `onion`.
- **Stage 2 — YOLOv8n-cls** (4-class defect classifier): 30 layers, **1.44M params**, 3.3 GFLOPs @ 224×224. **94.3% Top-1 accuracy**, **100% Top-5** (target ≥ 90%). Latency **1.9 ms GPU**. Classes: `healthy`, `mechanical_damage`, `rotten`, `sprouted`. Dataset: 2,669 crops (500 / 237 / 1,396 / 536) from two verified Roboflow sources; 70/15/15 split.
- **Metrology**: ArUco `DICT_4X4_50` card, 50.0 mm → planar homography (SVD/DLT) → tilt θ = arccos(aspect) for perspective tilt compensation. Height-above-plane focal compensation D_corrected = D_apparent × (1 − r/Z), Z ≈ 450 mm, removes a systematic **+8…15%** perspective overestimation. Diameter from `cv2.fitEllipse` major axis. Average sizing error **±0.8 mm** (worst ±1.2 mm; test-suite bound ≤ 1.5 mm). No-marker fallback: 55.0 mm Nashik Kharif median prior with `UNCALIBRATED — Indicative only` stamping.
- **Blemish metric (non-ML)**: CIELAB ΔE = √((0.4·ΔL)² + Δa² + Δb²) on the eroded mask; blemish if ΔE > 40.0; L* weighted 0.4 to suppress lighting gradients.
- **Dual-gating**: Sprouted p ≥ 0.65; Rotten p ≥ 0.70 OR (p ≥ 0.45 AND blemish ≥ 15%); Mechanical damage p ≥ 0.70 OR (p ≥ 0.45 AND blemish ≥ 20%).
- **Weight estimate**: prolate-spheroid volume V = (π/6)·D²·H × ρ = 0.98 g/cm³.
- **DoCA FAQ (active norm, reinstated 30 Jul 2026)**: bulb diameter 45–65 mm; Sound ≥ 85% (min); Rotten ≤ 2%; Sprouted ≤ 3%; Damaged ≤ 5%; size deviation ≤ 5%; surface blemish ≤ 5%. Timeline: standard → 2 Jun 2026 temporary relaxation (35–70 mm + URS) → 30 Jul 2026 reinstatement.
- **AGMARK (2004) size bands**: Extra Large > 65 mm; Grade-A 45–65 mm; Grade-B 35–45 mm; Grade-C < 35 mm. Quality tiers: Extra Class, Class I, Class II.
- **Rule engine**: deterministic Pydantic-based; policy changes never require model retraining; embeds FSSAI statutory wording.
- **Reporting**: dual output — JSON (`LotReportSummary`, Pydantic v2) + two-page A4 vector report branded **OnionGrade AI** (reference: `New_report_format.pdf`): header with LOT ID / date / audit hash; four procurement metadata cards; verdict hero card with sound-bulb share vs ≥ 85% target; photographic vs AI-annotated evidence pair; defect-breakdown table with **dual tolerance limits** (max vs reject thresholds); size categorization (Large / Medium / Small, ArUco 50 mm 3.1 px/mm); evaluation rationale; CV audit trail (agnostic NMS IoU 0.45, deduplication count, mean confidence); scale-calibration block (0.324 mm/px); operator record + pipeline verification hash (ISO 8601).
- **Stack**: Python 3.12 · Astral `uv` · FastAPI · Pydantic v2 · Ultralytics YOLOv8 8.3 · PyTorch 2.5 · OpenCV-headless 4.10 · ReportLab 4.2 · React 19.2 · Vite 8 · TailwindCSS 4.3 · ONNX Runtime.
- **Perf & quality**: 22/22 pytest tests passing; edge latency (M1+M2): GPU ~6.9 ms · Jetson Orin Nano ~15 ms · Intel i7 CPU ~47 ms · Raspberry Pi 5 < 100 ms.
- **Literature baseline**: Pawar & Deshpande (IEEE AIC 2024) — YOLOv8n binary healthy/diseased, Arduino rotating disc, **1 bulb/sec, no mm sizing**. Wang et al. (IEEE CAC 2025) — YOLOv11-seg + circular token, **±2.5 mm error, strictly perpendicular camera, no defect grading**. Vikhe & Patil (IEEE ICMSCI 2026) — pre-harvest foliar diseases, not post-harvest bulb. Chitkara/Graphic Era (2024) — smut severity. Koirala et al. (IEEE ICMLA 2025) — background-aware segmentation.
- **Live demo assets (NOT deck slides — used after slide 6)**: demo presets `11_demo_calibrated_pass.jpg` (7 bulbs, tilt 0.0°, mean Ø 56.3 mm, 100% Grade-A), `12_demo_defect_reject.jpg` (75% sprouted vs ≤ 3% cap → Non-Grade-A), `13_demo_36_bulb_crate.jpg` (36 bulbs in 35–48 ms, mean Ø 53.9 ± 16.3 mm), `14_demo_fallback_warning.jpg` (31 bulbs, no marker → amber banner), and the one-shot burner calibration (4.42 px/mm, 112.3 PPI).

## 3. Slide-by-Slide Brief (6 slides)

Every slide gets: title, on-slide copy (use my bullets verbatim or near-verbatim), image slot (`[IMAGE: filename] — caption`), and speaker notes (put these in Canva's Notes panel). The arc: **Problem → Solution → Why this design → Proof → Outcome → Live demo handoff.**

---

**Slide 1 — TITLE (dark purple background)**
- Title: **Onion Quality Assessment & Automated Lot Grading System**
- Subtitle: Replacing subjective eye-grading with sub-millimeter, audit-grade AI inspection at Indian onion procurement mandis
- Meta line: Project Defense · 2026 · [Student Name] · [Institution]
- Stat strip (4 large numbers): `96.7%` mask mAP · `94.3%` defect accuracy · `±0.8 mm` sizing · `<50 ms` per lot
- Notes: "Good morning. In NAFED and NCCF procurement centers, onion grading is still done entirely by eye. This project replaces that with an AI inspection system — one photo of a sampling tray, sub-millimeter measurements, defect grading, and an audit report in under 50 milliseconds."

**Slide 2 — THE PROBLEM (What we're solving)**
- Section: Problem
- Headline: **Onion grading is still done by eye — and that costs millions of rupees**
- Context line: The government procures ~5 lakh MT into the Central Buffer Stock from APMC mandis (Nashik belt) under the DoCA 45–65 mm norm — every lot visually appraised by a human grader.
- Bullets:
  - Subjective, fatigue-prone, lighting-dependent inspection → **farmer–trader disputes** over every rejection
  - Latent rot and hidden sprouts slip into CWC storage *chawls* → **30–40% post-harvest storage losses**
  - Manual reading cannot enforce the 45–65 mm norm or AGMARK tolerances → **statutory non-compliance**
  - Existing technology doesn't fit the field: 1-bulb/sec mechanical sorters, or lab cameras that break under handheld tilt (±2.5 mm error degrades to ~±8 mm)
- Notes: "Three failures: disputes, spoilage, non-compliance. And nothing in the literature is field-ready — it's either too slow, or glued to a lab bench."

**Slide 3 — HOW WE SOLVED IT (One photo → full inspection)**
- Section: Solution
- Headline: **One photo of a sampling tray → complete regulatory inspection → instant report**
- Pipeline flow (horizontal, 8 nodes): Capture → ArUco Calibration & Tilt Homography → Height Compensation → YOLOv8n-seg Segmentation → CIELAB ΔE Colorimetry → YOLOv8n-cls Defect Classification → Multi-Standard Rule Engine → JSON + Two-Page A4 Report
- Bullets:
  - Works on a **standard handheld smartphone photo** — no rigs, no conveyor belts
  - 50–100 bulb tray inspected end-to-end in **< 50 ms**
  - Sub-millimeter sizing (**±0.8 mm**), 4 defect classes, **DoCA + AGMARK dual grading**
  - Tamper-evident two-page report: defect-breakdown table, size bands, CV audit trail, verification hash
- `[IMAGE: 01_annotated_pipeline_sample.jpg] — Live multi-bulb overlay: polygon masks, per-bulb diameters in mm, quality verdicts`
- Notes: "Every stage after the neural nets is deterministic — that's what makes the report auditable. Same photo, same verdict, every time, in under 50 milliseconds."

**Slide 4 — WHY THIS DESIGN (the decisions that make it work)**
- Section: Why This Solution
- Headline: **Three decisions that make it accurate, fast, and field-proof**
- Three numbered blocks:
  1. **Decoupled two-stage model, not one monolithic YOLO** — a rot spot is ~4×4 px in the 640×640 tray shot and is destroyed by conv downsampling; Stage 1 localizes bulbs, Stage 2 inspects each bulb as a 224×224 crop (~10× magnification). Cheaper to retrain, edge-ready (3.26M + 1.44M params vs ~45M for Mask R-CNN).
  2. **ArUco calibration + height-above-plane compensation, not raw pixels** — tilt-tolerant homography; the onion's equator sits at Z − r, so D_corrected = D_apparent × (1 − r/Z) removes a systematic +8…15% size error → **±0.8 mm vs ±2.5 mm published SOTA**.
  3. **Deterministic rule engine + dual-gating, not end-to-end magic** — DoCA/AGMARK rules live in code (policy changes never require retraining); every defect flag requires corroborating evidence (model confidence + CIELAB blemish %); SHA-hashed audit trail from capture to certificate.
- `[IMAGE: 10_aruco_marker_50mm.png] — The printable 50 mm fiducial card`
- `[IMAGE: 02_comparison_old_vs_new.png] — Legacy single-stage vs decoupled pipeline (optional)`
- Notes: "These three decisions are the answer to 'why this solution': the two models fix the resolution problem, the calibration math fixes the perspective problem, and the rule engine fixes the trust problem."

**Slide 5 — PROOF (It works — and beats published baselines)**
- Section: Results
- Stat grid (large numbers, green where targets are exceeded): `96.7%` mask mAP@0.5 (target ≥ 85%) · `94.3%` top-1 defect accuracy (target ≥ 90%) · `±0.8 mm` sizing error (SOTA: ±2.5 mm) · `<50 ms` per lot (SOTA: 1 bulb/sec) · `22/22` tests passing
- Mini comparison table (Criteria | Pawar & Deshpande 2024 | Wang et al. 2025 | Ours):
  - Defect granularity: Binary only | None | **4 classes + CIELAB blemish**
  - Sizing: None | ±2.5 mm, perpendicular-only | **±0.8 mm with tilt + height correction**
  - Throughput: 1 bulb/sec | 1–3/sec | **<50 ms multi-bulb tray**
  - Regulatory mapping: None | None | **DoCA + AGMARK**
- `[IMAGE: 03_stage1_training_curves.png] — Stage 1 training curves (optional)`
- Notes: "Not just 'it works' — every DoD target was met or exceeded, and the two closest published systems each lack half of what procurement actually requires."

**Slide 6 — OUTCOME & WHAT'S NEXT (then a live demo)**
- Section: Impact
- Headline: **Disputes resolved by evidence, not argument**
- Bullets:
  - The artifact: a two-page OnionGrade AI report — verdict hero card, dual-tolerance defect table, size-band categorization, CV audit trail, audit hash → **tamper-evident proof for farmer–trader disputes**
  - Field-ready today: handheld, uncalibrated-fallback mode, ONNX edge runtimes (Jetson ~15 ms, Raspberry Pi < 100 ms)
  - Next: conveyor sorting on Jetson Orin Nano (10 t/hr) · e-NAM webhook bidding · cold-storage IoT bridge · NIR/hyperspectral sensing
  - Closing line: **Objective. Calibrated. Instant.** — the human-error loop is out of the procurement pipeline.
- `[IMAGE: 15_inspection_certificate.png] — Report page 1: verdict, defect breakdown, size categorization`
- `[IMAGE: 15b_inspection_certificate_p2.png] — Report page 2: rationale, audit trail, hashes (optional)`
- Notes: "That's the system on paper. Now let me show you it working live — I'll grade real onions right here in front of you in under a second." → **hand off to the live demo** (see Hard Facts › Live demo assets).

---

## 4. Rules for Generation

1. **Accuracy over flair**: every number must match the Hard Facts section exactly. If a stat doesn't fit comfortably, drop it — never round.
2. Formulas as plain text, not LaTeX.
3. Keep slide content tight: ≤ 5 bullets per slide; use the stat grids and the comparison table to carry density.
4. Use the placeholder frames for images exactly as specified; do not substitute generated illustrations in their place.
5. Put the speaker notes into Canva's Notes panel for each slide.
6. Slide order and count: exactly the 6 slides above. No extra slides, no "thank you / Q&A" slide — the deck ends on the outcome + live-demo handoff.

## 5. Appendix — Backup Q&A Flashcards (for the notes panel; optional extra content if the user asks)

1. **Why two models instead of one?** Spatial scale mismatch — a rot spot is ~4×4 px in the tray shot and collapses in conv downsampling; 224×224 crops magnify defects ~10×. Also: annotation efficiency, independent retraining, 1.9 ms classifier on edge.
2. **Why height compensation if you have the ArUco card?** The card is at distance Z; the onion's equator is at Z − r. Perspective magnifies closer objects → +8–15% error. D_corrected = D_apparent × (1 − r/Z).
3. **What if the operator forgets the card?** Graceful fallback to a 55 mm prior with an `UNCALIBRATED` stamp + amber banner; or one-shot burner calibration locks the device scale per shift (4.42 px/mm, 112.3 PPI).
4. **What if the phone is tilted?** ArUco aspect distortion recovers camera tilt angle θ = arccos(aspect) to monitor handheld geometry and log perspective tilt directly on the inspection certificate.
5. **Which standard is enforced?** DoCA FAQ reinstated 30 Jul 2026: 45–65 mm; Sound ≥ 85%; Rotten ≤ 2%; Sprouted ≤ 3%; Damaged ≤ 5%; size deviation ≤ 5%.
6. **Is this better than Pawar & Deshpande (2024)?** They run binary healthy/diseased at 1 bulb/sec on an Arduino disc with zero sizing — ours is multi-bulb, 4-class, sub-mm with regulatory mapping.
7. **Why not Wang et al. (2025)?** ±2.5 mm assumes a perpendicular camera; field tilt blows it up to ~±8 mm, and they have no defect grading. Ours: ±0.8 mm with tilt + height correction.
8. **How robust is the test suite?** 22/22 pytest cases covering APIs, Pydantic contracts, rule engine, and geometry with a ≤ 1.5 mm sizing-error bound.
9. **Dataset debugging story?** The first defect dataset silently remapped 22 classes to one `onion` label during export — diagnosed via data.yaml audit, discarded, rebuilt from two verified sources.
10. **Why is double-split mapped to damage?** Ruptured tunic exposes fleshy scales → moisture loss + fungal entry; DoCA/AGMARK count it under damage quota; merging fixed class imbalance.

## 6. Image Manifest (for the user, do not print on slides)

Used in this deck:

| # | File in `Presentation/images/` | Slide | Caption |
|---|---|---|---|
| 01 | `01_annotated_pipeline_sample.jpg` | 3 | Live multi-bulb overlay |
| 02 | `02_comparison_old_vs_new.png` | 4 (optional) | Monolithic vs decoupled pipeline |
| 03 | `03_stage1_training_curves.png` | 5 (optional) | Stage 1 training curves |
| 10 | `10_aruco_marker_50mm.png` | 4 | 50 mm ArUco fiducial |
| 15 | `15_inspection_certificate.png` | 6 | Report page 1 — verdict, defect breakdown, size categorization |
| 15b | `15b_inspection_certificate_p2.png` | 6 (optional) | Report page 2 — rationale, audit trail, hashes |

Kept for the **live demo** (after slide 6) — do not place on deck slides:

| # | File | Use in live demo |
|---|---|---|
| 11 | `11_demo_calibrated_pass.jpg` | Calibrated DoCA pass (7 bulbs, 56.3 mm, 100% Grade-A) |
| 12 | `12_demo_defect_reject.jpg` | Defective lot rejection (75% sprouted) |
| 13 | `13_demo_36_bulb_crate.jpg` | 36-bulb commercial crate |
| 14 | `14_demo_fallback_warning.jpg` | Uncalibrated fallback + burner calibration |
| 04–09 | `04_…–09_…` (training plots) | Backup evidence during Q&A |

## ⬇️ END OF PROMPT

---

## Local References (not part of the prompt)

- Main hub: [[Onion Quality Assessment]]
- Viva Q&A + cheat sheet: [[Viva and Interview Guide]]
- Live demo scripts: [[Demo Presentation Guide]]
- Math & derivations: [[Technical Approach]]
- Model specs: [[Model Architecture]]
- Standards & tolerances: [[Grade Definitions]]
- New report format spec: [[Report Structure]]
- Literature defense: [[ACADEMIC_RESEARCH_REPORT]]
- Roadmap: [[Roadmap]]