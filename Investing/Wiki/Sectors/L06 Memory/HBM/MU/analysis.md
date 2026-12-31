# MU — Analysis
*Layer 2 — Thesis, conviction, and scoring. Updated by: /score-ticker, /ticker-monitor (conviction + analyst + catalyst), /add-ticker (initial stub).*
*Last updated: 2026-06-17*

---

## One-Line Thesis
Only US-domiciled HBM supplier — stacked on every NVDA GPU — with structural AI demand tailwind and a NAND upside that the market is underpricing.

---

## Investment Thesis

> **Thesis established:** 2026-05-07
> **Last validated:** 2026-08-31
> **Drift status:** On track — HBM4 ramp on schedule; CY2026 supply contracted; $250M AI investment + $22B supply-deal book reinforce demand; SK hynix's Indiana HBM plant is a long-horizon (2030) watch item on the "only US-domiciled" claim; Nvidia's newly-unveiled alternative HBM technology is an escalated watch item on the "stacked on every NVDA GPU" claim, not yet confirmed enough to move drift — flagged for /dig. 09-24 (evening): a "winning by losing the HBM race" contrarian framing (limited HBM exposure as strength) adds a new counter-narrative thread to the same watch item, still unconfirmed.

Micron is a cyclical semiconductor company that has found a secular growth engine inside the AI capex supercycle. HBM3E is stacked directly onto NVDA's H200 and Blackwell GPUs — roughly 30% of the GPU's bill of materials — meaning every GPU shipped is a Micron revenue event. Historically memory was a brutal commodity business (DRAM, NAND), but HBM is different: it requires advanced packaging expertise, has a limited supplier base (Micron, SK Hynix, Samsung), and commands premium pricing with long-term supply agreements. Micron is gaining share vs. SK Hynix and is the only US-domiciled HBM supplier — giving it geopolitical tailwinds as the US pushes to onshore critical semiconductor supply.

The underappreciated secondary driver is NAND: agentic AI workloads require NVMe enterprise SSDs (RAG knowledge bases, document stores, retrieval indices) and edge NAND (automotive, laptop agents). This is a separate demand vector from HBM that accrues incrementally to Micron's NAND segment. The Technology Preferences registry (Race 1) rates NAND as the preferred AI memory architecture for agentic workloads — Micron has partial exposure to this thesis alongside SNDK (primary exposure).

**Key moat:** One of three HBM suppliers globally; US-domiciled (CHIPS Act); advanced packaging capability; DRAM/NAND vertical integration; long-term supply agreements with HBM pricing discipline.

**Key risks:** Memory cycle downturn in commodity DRAM/NAND; SK Hynix HBM lead; Samsung price competition; CapEx intensity ($25B+); cyclicality.

---

## Thesis Pillars
_The thesis as load-bearing claims. Status: On track / Behind / At risk · Trend ↑ ↓ →. /brief edits one row when news hits a pillar; /dig re-tests them all. Seeded 2026-12-18 from the evidence on file._

| Pillar | Status | Trend | Last evidence |
|--------|--------|-------|---------------|
| HBM demand and contracted supply | On track | ↑ | $32B commitments; 2027 near sellout (11-23) |
| Pricing from tight supply | On track | ↓ | 12-31 — December DRAM contract prices reported flat; TrendForce flags January demand |
| Only US-domiciled HBM supplier | On track | → | SK hynix Indiana plant is a 2030 watch item |
| Designed into every NVIDIA GPU | On track | ↓ | NVIDIA's alternative HBM technology is an escalated watch item |

---

## Scoring Summary
_Last scored: 2026-06-17 | [[Scoring Rubric]]_

| Criterion | Score | Evidence |
|-----------|-------|----------|
| Product (Love Factor) | 3/5 | One of three HBM suppliers; US-domiciled; switching costs high in HBM tier. NAND/DRAM still ~50%+ revenue — commodity competitive dynamics limit score |
| Pricing Power | 3/5 | HBM: long-term supply agreements with premium pricing; FY2025 gross margins +17pp to 41%. Commodity DRAM/NAND is price-taking; mixed story overall |
| Leadership & Alignment | 3/5 | Mehrotra is SanDisk co-founder (founder-equivalent); executed major HBM pivot since 2017; ~$25.4M equity comp aligns incentives. Specific share count not in wiki |
| Financial Health | 3/5 | FY2025 revenue ~$37.4B (+50% YoY), gross margin 41%; HBM ~$8B annualized run rate. Demand chain FCF-funded (NVDA + hyperscalers). $25B+ capex commitment is elevated; balance sheet specifics insufficient in wiki |
| Macro Environment | 4/5 | Multiple secular AI tailwinds; CHIPS Act geopolitical tailwind; NAND is preferred tech for agentic AI (Race 1, partial exposure); HBM is neutral/priced-in per Technology Preferences. 5-year demand visibility |
| Future Potential | 3/5 | HBM4 ramp (CY2026 supply contracted), NAND enterprise SSD (agentic AI), CXL memory modules adjacency. Thesis not yet fully validated beyond HBM; limited early NAND agentic revenue data in wiki |
| **Composite** | **6.5/10** | **Strong** |

**Valuation:** Insufficient data — analyst coverage blank; run /ticker-monitor --deep MU to populate. Earnings in 7 days (2026-06-24).
**Growth Potential:** — (pending real-time data integration)

## Risk Flags
_Evaluated: 2026-06-17_

| Flag | Status | Notes |
|------|--------|-------|
| Capex sustainability | WATCH | $25B+ capex commitment; FCF trajectory positive (FY2025 revenue +50%) but capex scale is aggressive; no debt/EBITDA ratio in wiki — run /ticker-monitor for balance sheet details |
| Demand chain health | CLEAR | Primary HBM customer is NVDA (FCF-funded); hyperscalers are downstream end-customer for AI compute; commodity DRAM/NAND demand diversified |
| Customer concentration | WATCH | NVDA likely top customer given HBM is ~30% of GPU BOM; specific % of revenue from NVDA not in wiki — run /ticker-monitor for 10-K customer data |
| Circular revenue exposure | WATCH | Minor: HBM → NVDA → AI cloud → hyperscaler loop; NVDA and hyperscalers are FCF-funded anchors so loop risk is limited, but neocloud end-customer exposure is partially circular |
| Rate sensitivity | WATCH | Insufficient data on debt terms; $25B+ capex program likely carries variable-rate debt exposure; run /ticker-monitor --deep for 10-K balance sheet |

---

## Conviction Log

| Date | Event | Δ Conviction | Why |
|------|-------|-------------|-----|
| 2026-09-02 | Micron's tightly-coupled DRAM claim (>10x HBM bandwidth) + NVIDIA Rubin CPX confirmed on HBM4 | ↑ | Micron's own next-gen roadmap item plus continued HBM4 pull-through from NVIDIA's next GPU architecture reinforce the demand-side thesis; a $100B backlog figure in the same cycle is unconfirmed and queued for /dig |
| 2026-09-09 | Antitrust lawsuit + director investigation disclosed | ↓ | New legal/governance risk, no detail at headline level — flagged for /dig before assessing materiality |
| 2026-09-09 | CXMT HBM3 yields collapse to ~25% (80/100 chips failing final tests) | ↑ | Partially rebuts the 09-08 downgrade's "Chinese competition" claim — China's leading HBM challenger is struggling to reach usable yields |
| 2026-08-31 | Nvidia officially unveils an alternative high-bandwidth memory technology (escalating the 08-28 NVHBM watch item) | ↓ | A named alternative to standard HBM stacking is a direct challenge to the "stacked on every NVDA GPU" moat claim if it reallocates design wins away from Micron; not yet confirmed at the detail level, so flagged for /dig rather than a drift change |
| 2026-08-31 | $250M AI capital commitment + $22B supply-deal book disclosed | ↑ | Two independent hard-number confirmations of the structural AI memory demand thesis, alongside the already-logged capex doubling and $50B-quarter framing |
| 2026-09-18 | Analysis: 3 companies have locked up 85% of HBM supply | ↑ | An oligopoly-concentration framing sharpens the supply-scarcity/pricing-power leg of the demand thesis; independent of the standing pace-setter/alt-HBM-tech /dig queue |
| 2026-09-23 | SK hynix's Indiana HBM plant hit with a lawsuit (basis unconfirmed) | → Neutral | Sharpens the standing "only US-domiciled" watch item from 08-28; a legal challenge could delay the competing plant, but magnitude is unknown at headline level — folded into the open /dig queue, not a drift change |
| 2026-05-07 | Note initialized; HBM thesis identified | → Neutral | Priority research candidate from NVDA ecosystem map; HBM as structural differentiator from prior memory cycles |
| 2026-05-19 | NVDA Q1 FY2027 earnings beat; MU named as HBM + SSD supplier | ↑ Strengthened | NVDA demand beat = direct pull-through on MU HBM3E allocation and pricing power heading into HBM4 ramp |
| 2026-06-17 | Score-ticker run; composite 6.5/10 Strong | → Neutral | Thesis confirmed: AI HBM demand is structural; NAND underappreciated. Score constrained by insufficient data (analyst coverage, balance sheet, ownership %) and partial tech alignment vs. SNDK pure-play |
| 2026-08-25 | CEO: AI memory supply may not catch up until 2028; Hot Chips 2026: HBM/DDR5 silicon gap widening | ↑ Strengthened | Direct executive confirmation of the structural demand tailwind, even as the stock sold off with the broader semiconductor group |
| 2026-08-26 | Rack-scale AI memory pooling breakthrough shown; separately, Barron's argues long-term contracts cap memory-boom upside; 8-K discloses an officer departure (unnamed) | → Neutral | Mixed: a genuine product proof point against a real nuance on upside capture — net doesn't move Drift; 8-K departure flagged for /dig before assessing management-continuity impact |
| 2026-08-28 | SK hynix breaks ground on first US HBM plant (Indiana), targeting 2030 | → Neutral | Long-horizon competitive watch item on the "only US-domiciled HBM supplier" claim — does not change the current-state moat, worth tracking as the build progresses. |
| 2026-08-28 (post-open) | Micron doubles capex as AI memory shortage deepens (TradingView) | ↑ Strengthened | A capital commitment is a stronger confirmation of the demand-crunch thesis than executive commentary alone — management is putting money behind the shortage claim. |
| 2026-08-31 (post-open) | "$50B quarter sets higher bar" for Sept 30 print; Samsung locks 70% of memory capacity into 2031 deals; HBM spot prices spike to 5× long-term contract levels | ↑ Strengthened | Independent, sector-wide confirmation of supply tightness (competitor capacity lock, spot-price spike) reinforces the demand-crunch thesis from the market-structure side, not just company commentary |
| 2026-09-08 (evening) | Formal downgrade to Hold citing contract risk + Chinese competition; CXMT confirmed #4 globally in HBM | ↓ | Third bearish counter-narrative on file (after Goldman-Neutral 09-07, Seeking Alpha downgrade 09-08) and the first to name a specific cause; CXMT's #4 ranking is the most concrete evidence yet behind the Chinese-competition thread — not enough alone to move Drift, but sharpens the standing /dig queue |
| 2026-09-16 (post-open) | SK Hynix reportedly considering US production partnership with Intel at Ohio facility | → Neutral | A second, sooner-sounding potential US HBM-production site beyond the 2030-horizon SK hynix Indiana plant already on file — still "considering"/speculation at headline level, sharpens rather than resolves the "only US-domiciled HBM supplier" watch item |
| 2026-09-17 (evening) | Intel CEO independently warns of deepening memory shortage; new capacity not ramping until 2028 | ↑ | Cross-vendor corroboration of the 08-25 CEO-sourced "supply may not catch up until 2028" claim — this time from Intel's own CEO rather than Micron's, an independent-source confirmation of the same structural tightness |
| 2026-09-23 | JPMorgan: HBM spec downgrade doesn't alter the underlying shortage; demand still projected at 63% CAGR 2026-2028 | ↑ | A new, named sell-side figure reinforcing the structural demand-tailwind leg, and the spec-downgrade-doesn't-change-shortage framing pre-empts a bear read on future HBM spec news |
| 2026-09-24 | "Micron Is Winning By Losing The HBM Race" — contrarian framing argues limited HBM exposure (vs. DRAM mix) is a strength | → Neutral | First counter-narrative to directly contradict the "stacked on every NVDA GPU" HBM-centric framing rather than just questioning valuation or citing Chinese competition; unconfirmed at headline level, folded into the standing pace-setter/alt-HBM-tech /dig queue |
| 2026-09-30 | FQ4 beat, FQ1'27 guide above estimates, data-center revenue +11x | ↑ | 8-K 2.02 filed; headline-level confirmation of AI/HBM demand leg. HBM mix, margins and Netlist ITC risk unverified — /dig MU |
| 2026-11-23 | $32B customer commitments; 2027 capacity near sellout; Samsung sold out to 2029 | ↑ | This extends contracted demand into 2027 and shows the supply squeeze is industry-wide, which supports pricing. The figure comes from one aggregator and conflicts with earlier book sizes, and the stock fell 14% Friday regardless. |
| 2026-11-30 | Micron warns DRAM supply tighter in 2027–28; +4% pre-open | ↑ | The company's own supply warning extends the contracted-supply leg two years and the opening move agrees. Headline-level; Taoyuan labor dispute is the capacity-timing offset. |

---
| 2026-10-01 | FQ4 beat, ~$150B contract book; capex guide sold off | → | Demand and visibility legs confirmed by the print and a contract book above annual revenue; market is pricing higher capex as an FCF drag. Headline-only — /dig MU to size it. |
| 2026-10-12 | 10-K filed; buyback ceiling to $35.16B; Maia 300 uses 288GB HBM4 | ↑ Strengthened | HBM4 content on a hyperscaler accelerator plus capital return confirm the demand leg; Netlist-related Munich ban remains the offset. 10-K unread — /dig MU --filings-only. |
| 2026-10-28 | SK Hynix Q3: DRAM/HBM sold out through 2029; MU +3% in sympathy | ↑ Strengthened | Peer primary-source claim of multi-year sold-out supply backs the contracted-supply leg; Samsung share and Rubin 8-Hi questions remain open for /dig. |
| 2026-12-17 (end-of-day) | FQ1 beat/raise, $36B buyback, $25B NY HBM packaging plant | ↑ | The 8-K confirms the AI-demand leg on primary-source numbers, and a New York packaging site extends the US-domiciled moat into HBM packaging. |
| 2026-12-23 (end-of-day) | BofA: "absolutely no slowdown" in Micron HBM pricing | ↑ | Supports the tight-supply pricing leg after the Wells downgrade. It is one analyst's view, seen at headline level. |
| 2026-12-28 (end-of-day) | Citi, UBS: NAND weakening, DRAM steady; BofA target $1,100 on HBM | → | The HBM and DRAM legs are backed by three houses, while the NAND-upside leg weakens. SK hynix starting HBM4E is a competitive watch item. Drift unchanged. |
| 2026-12-29 (morning) | Pentagon delists CXMT; TrendForce warns of 8% NAND price drop | ↓ | A fourth DRAM supplier becomes easier for Western buyers to use, which bears on the pricing leg. TrendForce still sees DRAM prices rising and CXMT trails in HBM, so drift is unchanged. /dig MU. |
| 2026-12-29 (end-of-day) | TrendForce: memory price gains slow to 3–8%; seventh straight decline | ↓ | Prices are still rising, so the pricing pillar stays On track with a down trend. Sold-out 2027 HBM supports the demand leg. /dig MU. |
| 2026-12-31 (morning) | December DRAM contract prices reported flat; TrendForce flags January demand risk | ↓ | First sign of the slowdown in actual contract prices rather than forecasts. Flat is not falling and 2027 HBM is still called sold out, so the pillar stays On track with a down trend. /dig MU. |

## Cross-Ticker Signals

| Date | Direction | Other Ticker | Signal | Implication |
|------|-----------|-------------|--------|-------------|
| 2026-05-19 | Receives | NVDA | NVDA Q1 FY2027 earnings event; MU named in earnings shockwave infographic as HBM and SSD supplier | HBM is ~30% of GPU BOM — NVDA demand beat is a direct pull-through on MU HBM3E allocation and pricing power heading into HBM4 ramp |

---

## Catalyst Timeline
- [ ] Q3 FY2026 earnings (2026-06-24) — HBM revenue %, HBM4 ramp update, NAND gross margin recovery
- [ ] HBM4 (>11 Gbps) volume ramp — on track for Q2 CY2026; CY2026 supply already contracted
- [ ] CHIPS Act funding disbursements (Idaho Boise fab, New York fab)
- [ ] SK Hynix / Samsung HBM competitive positioning update
- [ ] AI server demand from hyperscalers (proxy for HBM pull-through)
- [ ] NAND margin recovery as enterprise SSD cycle inflects (agentic AI storage demand)

---

## Analyst Coverage
*(Rating changes, price target moves, notable commentary — append-only)*
*(No entries yet. Run /ticker-monitor --deep MU to populate from EDGAR + news sources.)*

---

## Technology Alignment
*Maps this ticker to active technology races in [[Technology Preferences]]. Drives the Macro Environment score and relative weighting vs. sector peers.*

| Technology | Preference | This Ticker's Exposure | Weighting Implication |
|-----------|-----------|----------------------|----------------------|
| NAND Flash (Race 1) | ↑ High conviction — preferred for agentic AI | Partial (~50%+ revenue) | Market weight (SNDK is the pure-play overweight; MU is partial beneficiary) |
| HBM4 (Race 1) | → Neutral (priced in; GPU-tied) | Partial (HBM narrative; supply agreements through CY2026) | Market weight — HBM thesis is already well-recognized |
| CXL Memory (Race 4 adjacency) | Watch | Indirect (early-stage modules) | No weighting change |

**Net tech alignment:** Partial tailwind — NAND exposure to preferred agentic AI thesis is real but not pure-play. HBM is neutral/priced-in. Net position is market weight vs. memory sector peers; underweight vs. SNDK on tech preference.

---

## Ecosystem Links
- [[SNDK]] — NAND pure-play; primary in Race 1; overweight vs. MU on tech alignment
- [[NVDA]] — Primary HBM demand source; cross-ticker signal emitter (NVDA earnings → MU HBM read-through)
- [[Investing/Wiki/Sectors/Memory/_Supply Chain Map]] — Memory sector supply chain map
