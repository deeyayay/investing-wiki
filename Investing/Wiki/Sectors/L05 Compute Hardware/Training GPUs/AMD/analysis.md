# AMD — Analysis
*Layer 2 — Thesis, conviction, and scoring. Updated by: /score-ticker, /ticker-monitor (conviction + analyst + catalyst), /add-ticker (initial stub).*
*Last updated: 2026-06-16*

---

## One-Line Thesis
AMD leverages Zen and CDNA architecture leadership to capture data center compute share as the credible, open-source alternative to Nvidia's AI GPU monopoly.

---

## Investment Thesis

> **Thesis established:** 2026-06-16
> **Last validated:** 2026-06-16
> **Drift status:** On track — MI300/MI350 ramping; AI GPU revenue tracking $14-15B CY2026

Advanced Micro Devices designs and sells high-performance CPUs and GPUs across three segments: Data Center (EPYC server CPUs + Instinct AI accelerators), Client (Ryzen desktop/laptop CPUs + Radeon GPUs), and Embedded/Gaming. AMD is fabless — it designs chips and outsources manufacturing to TSMC — which keeps capex light and lets it ride TSMC's leading-edge process nodes. The Data Center segment has become the primary revenue and earnings driver, accounting for $5.8B of Q1 2026's $10.3B total revenue (+57% YoY).

AMD is executing a textbook "credible second source" strategy in AI infrastructure. Hyperscalers and cloud providers are structurally motivated to avoid single-vendor GPU lock-in, and AMD's MI300/MI350 Instinct accelerators have delivered the performance headroom necessary to earn rack space alongside Nvidia. AI accelerator revenue is tracking toward $14–15B in CY2026, up from near-zero in 2022. EPYC server CPUs have taken meaningful share from Intel across every major cloud. Lisa Su's annual cadence of architecture refreshes (CDNA 3 → CDNA 4 → CDNA Next) keeps AMD competitive on a roadmap basis, and ROCm's open-source positioning is a deliberate long-term answer to CUDA lock-in.

AMD's durable advantage rests on three interlocking pillars: (1) proprietary Zen CPU microarchitecture — AMD now leads Intel on performance-per-watt in server; (2) x86 duopoly with Intel — only two companies can design x86 server CPUs, creating a structural floor; and (3) the CDNA accelerator platform paired with ROCm, an open-source software stack that reduces switching costs vs. Nvidia CUDA and appeals to hyperscalers building multi-vendor AI infrastructure.

Nvidia commands ~86% of AI accelerator market share and has an 18-year head start building the CUDA software ecosystem — developer mindshare, pre-trained models, and toolchains are deeply entrenched. ROCm compatibility gaps remain a real friction point in enterprise and research workloads. US-China export controls are directly impairing AMD's China data center revenue (China was ~20–25% of data center sales prior to controls). At ~58x forward P/E, AMD's valuation embeds significant execution on a $14B+ AI revenue trajectory — any guidance miss or hyperscaler capex digestion pause could compress multiples sharply.

**Key moat:** x86 server CPU duopoly + proprietary CDNA architecture + open-source ROCm differentiates AMD as the credible multi-vendor AI alternative.

**Key risks:** Nvidia CUDA ecosystem lock-in, US-China export controls, hyperscaler custom silicon (TPU/Trainium/Maia), and 58x multiple leaving no room for execution misses.

---

## Thesis Pillars
_The thesis as load-bearing claims. Status: On track / Behind / At risk · Trend ↑ ↓ →. /brief edits one row when news hits a pillar; /dig re-tests them all. Seeded 2026-12-18 from the evidence on file._

| Pillar | Status | Trend | Last evidence |
|--------|--------|-------|---------------|
| AI GPU revenue ramp | On track | ↑ | Record Q2 revenue, ~+50% YoY (09-07) |
| Credible alternative to NVIDIA | On track | ↑ | Meta partnership advances (10-27) |
| Customer demand durability | On track | → | 10-12 'customer reset' headlines unconfirmed — watch |

---

## Scoring Summary
_Last scored: — | [[Scoring Rubric]]_

| Criterion | Score | Evidence |
|-----------|-------|----------|
| Product (Love Factor) | —/5 | |
| Pricing Power | —/5 | |
| Leadership & Alignment | —/5 | |
| Financial Health | —/5 | |
| Macro Environment | —/5 | |
| Future Potential | —/5 | |
| **Composite** | **—/10** | |

**Valuation:** — (not yet scored)
**Growth Potential:** — (pending)

---

## Conviction Log
<!-- Append-only. One row per event that shifts or confirms your view. -->
<!-- Δ Conviction: ↑ Strengthened / ↓ Weakened / → Neutral -->

| Date | Event | Δ Conviction | Why |
|------|-------|-------------|-----|
| 2026-08-26 | Raymond James upgrades to Strong Buy, argues AMD "could outperform Nvidia" | ↑ Strengthened | Analyst reasoning directly backs the open-source-alternative share-capture thesis |
| 2026-09-01 | AMD launches a Sovereign AI Platform in Saudi Arabia | ↑ Strengthened | New international deployment channel outside the core hyperscaler MI300/MI350 ramp — supports the data-center compute-share-capture thesis with a distinct growth vector |
| 2026-09-07 | Record Q2 revenue, up ~50% YoY; raised CPU market outlook | ↑ Strengthened | First hard revenue print logged against the "$14-15B CY2026 AI GPU revenue" tracking claim |
| 2026-10-12 | 'Customer reset' / OpenAI revenue-gap demand-risk coverage | → Watch | Headline-only; no AMD or customer confirmation. Pairs with Helion launch. Flag for /dig before moving drift. |
| 2026-10-27 | AMD–Meta strategic partnership advances (terms unseen) | ↑ Modest | Supports the credible-alternative leg with a top hyperscaler; headline-level, confirm on earnings. |

---

## Cross-Ticker Signals
<!-- Log signals this ticker emits to or receives from other monitored names. -->

| Date | Direction | Other Ticker | Signal | Implication |
|------|-----------|-------------|--------|-------------|

---

## Catalyst Timeline
- [ ] Q2 FY2026 earnings (~late July/early August 2026) — data center guidance key
- [ ] MI350 (CDNA 4) volume ramp milestones — watch for hyperscaler design-win announcements
- [ ] ROCm major release — each improvement closes gap to CUDA; watch developer adoption metrics
- [ ] China export control developments — any relaxation is direct upside to data center TAM

---

## Analyst Coverage
*(Rating changes, price target moves, notable commentary — append-only)*

---

## Technology Alignment

| Technology | Preference | This Ticker's Exposure | Weighting Implication |
|-----------|-----------|----------------------|----------------------|
| AI Accelerators (GPU/ASIC) | Strong tailwind | Primary — MI300/MI350 Instinct line | Overweight vs. traditional semi peers |
| Server CPUs (x86) | Tailwind | Primary — EPYC taking Intel share | Positive; structural multi-year share gain |
| ROCm / Open ML Software | Emerging tailwind | Core strategic bet | Long-dated; depends on developer adoption |

**Net tech alignment:** Tailwind — directly exposed to AI infrastructure capex buildout at L05

---

## Ecosystem Links
- [[Compute Hardware/_Sector Framework.md]]
- [[Compute Hardware/NVDA/analysis.md]] — primary competitor; AMD positions as open alternative
- [[Interconnect/CRDO/analysis.md]] — AMD EPYC servers use high-speed SerDes interconnect
- [[Semiconductor Foundry/TSM]] — AMD fabless; fully dependent on TSMC for leading-edge nodes
| 2026-09-29 | AMD to acquire World Labs, $8.2B all-stock; 8-K item 3.02 | → | Extends AMD into world-model/spatial-AI software, away from the Nvidia-alternative GPU-share leg; all-stock means dilution. Direction unclear pending /dig on rationale and share count. |
| 2026-11-03 | Q3 print: data center ~2x, Q4 guide above consensus (headline-level) | ↑ Strengthened | Backs the data-center share-capture leg; 8-K unread, so no drift change — /dig AMD |
