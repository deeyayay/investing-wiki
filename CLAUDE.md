# Investing Wiki

Investment research knowledge base. All paths are relative to the repo root.

## Folder Structure

```
Investing/
  Raw/
    Inbox/Tweets.md          ← staging area for sentiment ingestion
    Inbox/watchlist-refresh-digest.json ← headline digest written by scripts/watchlist_refresh_fetch.py
    Sentiment/               ← individual signal notes (one .md per signal)
    Filings/                 ← SEC filing documents by ticker
  Output/
    Digest/                  ← datestamped daily news digests (YYYY-MM-DD-daily-news.md)
    Dashboard/               ← generated HTML dashboards (index.html + YYYY-MM-DD.html)
  Wiki/
    Reference/
      Monitor Registry.yaml        ← master ticker index (machine-readable YAML)
      Topics.yaml                  ← theme registry (news themes, not tickers)
      Macro Drivers.yaml           ← market-wide forces, rated by /brief (top of the funnel)
      Theme Map.yaml               ← each theme layer → sectors + direct drivers (funnel step 2)
      Catalysts.yaml               ← hand-entered dated events (tariff deadlines, rules, launches)
      Earnings Calendar.json       ← next earnings per ticker — written by the fetcher (funnel step 3)
      Sentiment Index.md           ← aggregated sentiment tracking
      Watchlist.md                 ← core holdings + speculative + compounders
      AI Buildout Stack.md         ← canonical 12-layer taxonomy + dashboard JSON
      Dimension Map.md             ← sector registry, folder slugs, D1–D5 → layer crosswalk
      Ecosystem Interrelationships.md ← cross-sector dependency graph
      _facts-template.md           ← Layer 1 template (YAML frontmatter schema)
      _analysis-template.md        ← Layer 2 template (thesis + conviction)
      _signals-template.md         ← Layer 3 template (news + audit trail)
      _Signal Template.md          ← template for signal notes
      Ecosystem Maps/              ← supply chain and ecosystem diagrams
    Sectors/
      [Sector Name]/
        [TICKER]/
          facts.md     ← Layer 1: YAML frontmatter (machine-readable KB facts)
          analysis.md  ← Layer 2: thesis, conviction, scoring, catalysts
          signals.md   ← Layer 3: news log, sentiment, research audit trail
        _Supply Chain Map.md ← company-agnostic tier diagram (legacy; /map-sector archived)
        _Customer Matrix.md  ← supplier × end-customer dependency table
        _Sector Framework.md ← sector thesis — written LAST, after map + matrix exist
scripts/
  watchlist_refresh_fetch.py ← zero-token news + filings + topics fetcher for /brief (stdlib only)
  test_watchlist_fetch.py    ← guard tests for the fetcher (no network)
  repair_registry.py         ← rewrite registry path/sector/layout to match disk
  check_registry.py          ← verify the registry; exit 1 on any error
gemini-scribe/
  Prompts/                   ← reusable prompt templates
  Scheduled-Tasks/           ← scheduled task state (JSON)
.claude/
  commands/                  ← the loaded skills (brief, dig, track, untrack, dashboard)
  archived-commands/         ← 13 unloaded skills kept for reference
  settings.json              ← project-level permission allowlist
```

## Three-Layer Architecture

Each ticker has three files in a dedicated folder. Skills read only the layers they need.

| Layer | File | Format | Contents | Update cadence |
|-------|------|--------|----------|----------------|
| 1 — Facts KB | `facts.md` | YAML frontmatter | Company identity, management, earnings history, SEC filings, moat classification, score metrics | Earnings events, new filings, material changes only |
| 2 — Analysis | `analysis.md` | Structured markdown | One-Line Thesis, Investment Thesis, Scoring Summary, Conviction Log, Cross-Ticker Signals, Catalyst Timeline, Analyst Coverage | After scoring runs, conviction events, analyst moves |
| 3 — Signals | `signals.md` | Append-only log | News & Alpha Log, Social Mentions, Research Log | Daily / on-demand (high frequency) |

**Token efficiency:** Skills read only the layers they need. `/brief` reads one pre-filtered digest and then only the analysis.md of tickers it actually writes to. `/dig` is the only skill that reads facts.md, filings, or the web — and only for one ticker at a time.

**Obsidian:** facts.md YAML frontmatter renders as a Properties panel in Obsidian. analysis.md and signals.md render as standard markdown.

## Available Skills

Five skills — four for the loop, one for the surface you read it on. Everything else was
archived on 2026-08-23 to `.claude/archived-commands/` — unloaded, not deleted; see the README.

| Skill | Usage | When |
|-------|-------|------|
| `/brief` | `/brief [--all] [--hours H] [--tickers CSV] [--no-topics] [--no-push]` | **The daily pass.** Script fetches news + SEC filings + topic themes at zero model tokens; Claude triages the digest against each One-Line Thesis. Material → signals.md, drift → analysis.md, summary → Output/Digest. Also files social signals staged in Tweets.md. Never searches. |
| `/dig` | `/dig TICKER [--filings-only] [--score] [--no-push]` | On-demand deep dive when `/brief` flags something a headline cannot settle. Reads actual filings, re-tests the thesis leg by leg. The expensive one — use it on a handful of names. |
| `/track` | `/track TICKER [--sector "S"] [--tier core\|rocket\|compounder] [--note "why"]` | Put a name on the watchlist: registry entry + one-file page + Watchlist row. No three-layer scaffolding, no research pass. |
| `/untrack` | `/untrack TICKER [--no-push]` | Take a name off the watchlist: deletes its `Watchlist.md` rows so `/brief` stops scanning it. Non-destructive — registry entry, page and history stay, so `/track` undoes it. Asks before removing a Core Holdings row. |
| `/dashboard` | `/dashboard [--refresh-data] [--stack-only]` | Deploy/refresh the GitHub Pages dashboard — **the read surface.** The 12-layer stack map, sector drill-downs, ticker pages, and the brief's digest. Phone-friendly. |

### Output — where this gets read

`https://deeyayay.github.io/investing-wiki/` is the single destination. The Watchlist tab fetches
the digest from `master` at page load, so **a `/brief` push updates the deployed dashboard with no
redeploy.** There is no Slack/Notion/Obsidian mirror by design — one surface, nothing to sync.

**The dashboard is read-only, and holds no GitHub token.** `Watchlist.md` is the source of truth
and a static page can only write to it by carrying a token, so the Watchlist tab shows the list
live and instead *copies the command*: "Track a ticker" copies `/track TICKER`, each card's
**Untrack** copies `/untrack TICKER`. Run it in Claude Code; the push it makes is what the page
reads. Adding or removing names is therefore a desk action, not a phone one.

Consequence: changing the digest schema in `scripts/watchlist_refresh_fetch.py` without updating
the tab in `index.html` makes a section *silently vanish* rather than error. Keep them in step.

### Scheduling — and the environment it must run in

Two Routines run `/brief` on weekdays, both **pinned to `env_01QnkyPvexoVFiduw3Bd4MK6`
("Custom Cloud Env")**:

| When (UTC) | US Eastern | Trigger ID | Catches |
|---|---|---|---|
| `15 14 * * 1-5` | ~10:15am | `trig_01UffnvE7j3KE3SYWHxPz9fn` | overnight + pre-market + the first 45 min of trading |
| `30 1 * * 2-6` | ~9:30pm | `trig_01HGRMHZXwBLith1EuQab4b9` | midday, the close, and the full after-hours filing window |

Each fires a **fresh session** (no carried context) and pushes to `master` when it finishes.

**The times track when the owner reads, not market milestones.** He checks about an hour after
the open — so a pre-market run is stale and, worse, structurally cannot contain the opening
reaction he is looking for — and again last thing at night, by which point the after-hours 8-Ks
have landed. Each pass runs shortly *before* a reading, and the two together split the day with
no gap.

**The evening cron is `2-6`, not `1-5`, and that is not a typo.** 9:30pm US Eastern is 01:30 UTC
the *next day*, so weekday-evenings in Eastern are Tue–Sat in UTC. Setting `1-5` here would run
Sunday nights and skip Friday.

**A Routine also needs a repository attached, and the MCP tool cannot attach one.**
Verified 2026-08-25: both Routines fired three times (24 Aug 11:33 and 21:37, 25 Aug 14:19 UTC)
and committed nothing. A session created without an explicit source gets **no repo** — the
environment does not supply one — so `git checkout master` fails and the run dies before it does
any work. Symptoms, none of which look like an error:

- the digest on `master` simply stops advancing
- `list_triggers` shows `last_fired_at` but **no `last_run`** — the run never got far enough to record
- nothing appears in the session list, because trigger-fired runs are excluded from it

Diagnosis: read the trigger's `job_config.ccr.session_context`. A working Routine carries
`sources` (and `outcomes`) naming the repo; one created through `create_trigger` carries only
`allowed_tools`. **Create brief Routines from the claude.ai Routines UI**, where a repository can
be attached — `create_trigger` has no source parameter, so a Routine made that way can never run
this repo's skills.

**The environment pin is load-bearing, not a detail.** The account has two environments:

| Environment | Egress |
|---|---|
| `env_01QnkyPvexoVFiduw3Bd4MK6` — Custom Cloud Env | Google News + SEC reachable — **the sanctioned one** |
| `env_01FdfJe45TiM8KuNNWuvkwau` — Default Cloud Environment | everything blocked |

The Default environment is where this pipeline sat dead for seven weeks. A Routine that inherits
or defaults into it produces a well-formed digest with zero headlines and no error, which is
indistinguishable from a quiet day. If briefs go quiet, **check which environment fired before
looking for a bug** — and note the fetcher's non-zero exit is now the tripwire for exactly this.

Timezone caveat: cron is fixed UTC while US Eastern shifts. These fire an hour earlier in local
terms once EST starts on 1 November 2026 — re-cut to `15 15 * * 1-5` and `30 2 * * 2-6` then to
hold 10:15am / 9:30pm Eastern.

Both Routines run on **`master`**, and the deployed dashboard reads the digest from `master`. A
brief that runs on a branch is invisible.

### The loop

```
/brief                  → daily; flags what moved and what drifted
  ├─ discovered: TICK   → /track TICK      (a lead worth watching)
  └─ deep-pass: TICK    → /dig TICK        (a question headlines can't answer)
/dig TICKER --score     → establishes a thesis, scores it, updates the registry
/untrack TICKER         → stops the daily scan; keeps the page and history (undo: /track)
```

A name earns depth rather than starting with it: `/track` costs a row, `/dig`
costs a research pass, and only names that survive both get three-layer files.

## Key Reference Files

### Macro Drivers — the top of a top-down funnel

The wiki is moving to a top-down read: **macro → sector → theme → technology → company**.
Steps 1 (macro → sector), 2 (sector → theme layer), 3 (layer → company) and 4 (drill-down +
mismatch flags) are live.

`Investing/Wiki/Reference/Macro Drivers.yaml` holds 8 market-wide forces (rates, inflation,
growth, the dollar, oil, trade, US–China tech controls, Big Tech AI spending). They are **not**
AI-specific: each one pushes on the 11 standard market sectors, and a `-` prefix on a sector
means the effect runs the other way for it (cheap oil helps airlines, hurts producers).

- The fetcher gives every driver a news query (zero tokens) and writes `macro` (every driver,
  rated or not) plus `sector_pressure` (tailwind +1 / headwind −1 per listed sector, summed)
  into the digest. `--no-macro` skips it. Macro hits, like topic hits, never count as content
  for the empty-digest guard and feed no discovery.
- `/brief` rates drivers that were in the news (`tailwind` / `neutral` / `headwind`), editing
  only `status`, `as_of`, `note`, and only on a change of direction, then runs
  `python3 scripts/watchlist_refresh_fetch.py --sync-macro` so the digest carries the new rating.
- The dashboard's **Macro** tab renders both: a sector pressure chart and one card per driver.
  Pressure is direction, not a forecast. Changing the `macro` / `sector_pressure` schema in the
  fetcher without updating `renderMacroTab` in `index.html` makes the tab go blank, not error.

**Step 2 — theme layers.** `Investing/Wiki/Reference/Theme Map.yaml` maps every layer and rail
of the dashboard's three stacks (AI Buildout, Robotics, Healthcare) to its sectors and to any
driver that hits it directly (`-` = inverted, e.g. export controls help non-Chinese miners).
The fetcher writes `layer_pressure[theme][layer]` = average of the layer's sector scores + its
direct driver effects, on every fetch and every `--sync-macro`. The stack map tints each layer
(red/green edge, a `macro ±N` pill, a "why" line) and the Macro tab lists the most-hurt and
most-helped layers. A `note:` marks a debatable mapping (⚑ on the map). The tests fail if a
theme or layer in the map is missing from the `STACKS` registry in `index.html`, or vice versa.

**Pushing to `master` does not deploy the page.** GitHub Pages serves the `gh-pages` branch;
the digest (ratings, pressure) updates live from `master`, but any `index.html` change goes
live only after `/dashboard` copies it to `gh-pages`.

**Step 3 — companies: pillars, catalysts, attention.** All zero model tokens except writing pillars.

- **Thesis Pillars** — a `## Thesis Pillars` table in each `analysis.md` (above Scoring Summary):
  3–5 load-bearing claims, each On track / Behind / At risk with a trend. `/dig` creates and
  re-tests them; `/brief` only moves one row's status when news hits it. The fetcher reads them
  into `pillar_index`. Seeded 2026-12-18 for the 24 watched names with an `analysis.md`.
- **Catalysts** — refetched at most weekly (`.catalyst-cache.json` in Inbox, **committed** so
  fresh cloud checkouts keep it): earnings estimated from each company's SEC 8-K **Item 2.02**
  history (same quarter last year + 52 weeks, landing within days), upgraded to `announced` when
  a headline says "X to report results on <date>"; FOMC decision days scraped from
  federalreserve.gov; jobs reports from the BLS rule; plus `Catalysts.yaml`. Foreign listings have
  no EDGAR history — enter their dates by hand in `Earnings Calendar.json` as `"confidence": "manual"`.
- **Attention** — each name scored: pillar at risk 2, behind 1, drifting 2 / broken 3, earnings
  ≤7d 2 (≤14d 1), +1 for layer macro ≤ −3 only if already flagged. The **Focus** tab shows the
  ranked list (score ≥ 2), a week-by-week calendar, and each layer's names ranked by pillar health;
  pillars also show on Watchlist cards and as a dot on stack-map chips.
- `--sync-macro` also re-reads pillars and drift and rebuilds `catalysts` + `attention` from the
  cache, so run it after any `/brief` or `/dig` edit. `--no-catalysts` skips the pass;
  `--refresh-catalysts` forces the weekly refetch. Changing the `attention` / `catalysts` /
  `pillar_index` / `mismatches` schema without updating `renderFocusTab` / `renderDrill` blanks them.
**Step 4 — drill-down and mismatch flags.** Zero model tokens.

- **Drill-down** (top of the Macro tab): pick a driver or a sector → the sectors it pushes on →
  the theme layers it lands on, each with *this driver's share* of the layer's score (the same
  decomposition the fetcher uses, split per driver) → the watched names in each layer with their
  pillars. An unrated driver still shows its exposure via `layer_pressure[..].links`.
- **Mismatch flags** — `attention[].mismatches`, where two views of a name disagree:
  `drift_vs_pillars` (drift On track, a pillar at risk or half behind), `pillars_vs_drift`
  (drifting, every pillar on track), `against_macro` (pillars holding, layer ≤ −3),
  `company_specific` (layer ≥ +1, name slipping), `peer_laggard` (pillar health ≥ 0.5 below the
  median of ≥ 3 names in its layer). Flags explain, they never add attention points. Shown as ⚑
  and in the Focus tab's **Mixed signals**. A drift flag means one of the two is stale — `/dig`.
- **Registry CIKs are verified** against SEC's ticker list by `check_registry.py`. A wrong CIK is
  silent: on 2026-12-18 twelve were wrong (ANET pointed at another company), so the brief showed
  the wrong filings and earnings estimates came from the wrong history.

### Topics — theme coverage alongside tickers

`Investing/Wiki/Reference/Topics.yaml` tracks **themes**, which the ticker-keyed registry cannot:
a subject stays invisible until you already own a name in it. Seven topics today. Each carries a
news `query`, the registered `tickers` it bears on, and `gaps` — names that matter to the theme but
are not registered, which doubles as the `/track` queue.

The daily pass scans topics alongside tickers into the same digest (`--no-topics` to skip). Topic
headlines also feed a **discovery funnel**: company names are matched against SEC's registrant list
(10,403 companies, cached weekly at `Investing/Raw/Inbox/.sec-company-tickers.json`) and anything
untracked lands in the digest's `discovered` list. These are candidates for triage, deliberately
*not* auto-written into the registry — a regex match is a lead, not a decision.

Topic hits do **not** count as content for the empty-digest guard. A run whose ticker pass wholly
failed is broken even if the themes came back fine.

### News + filings providers

`scripts/watchlist_refresh_fetch.py` fetches from independent providers so one blocked host
degrades a run instead of killing it. Both cost **zero model tokens**.

| Provider | Source | Emits |
|---|---|---|
| `googlenews` | Google News RSS | `kind: news` |
| `edgar` | SEC `browse-edgar` atom feed per CIK | `kind: filing` |

Filings rank above headlines in the digest — a primary source outranks a story about it. Tickers
with `cik: null` (foreign listings) skip EDGAR silently; that is not an error.

**`WebSearch` is deliberately not a provider.** It is a model tool, so its results land in
context — roughly two orders of magnitude more expensive per run than this script. Reserve it for
a single ticker on demand, never the daily loop.

**SEC requires a contact email in the User-Agent** or it answers 403. The default is a placeholder;
set `SEC_USER_AGENT="your-name your@email"` so SEC can reach you before they rate-limit you.

Exit status: `0` ran clean · `1` a provider was dead, or an empty digest would have overwritten a
good one. A provider that answers 200 with zero items counts as dead — that silent mode is how the
pipeline stayed broken for seven weeks. Run `python3 scripts/test_watchlist_fetch.py` after
touching any of this.

- **Monitor Registry** (`Investing/Wiki/Reference/Monitor Registry.yaml`) — machine-readable YAML index. All skills read this to locate ticker folder paths. Format: `TICKER → { sector, path, layout, score }` + `candidates:` list.

### Registry path convention

Sector folders are **layer-prefixed on disk** (`L05 Compute Hardware`, `L07 Interconnect`); the
un-prefixed folders `Edge & Physical AI`, `Power`, `Security`, `Space & Comms` sit outside the
12-layer stack and stay as-is. The registry's `sector:` is that top-level folder name with any
`Lxx ` prefix stripped — so `sector` and `path` can never disagree.

Each ticker carries a `layout:` field naming what its `path:` points at:

| `layout` | `path:` points to | Meaning |
|---|---|---|
| `three-layer` | a folder | holds `facts.md` + `analysis.md` + `signals.md` |
| `legacy` | a single `.md` file | not yet migrated — run `/dig TICKER` |
| `unpaged` | (stale, ignore) | registered but no page exists on disk yet |

**Renaming a sector folder breaks every skill.** After any rename, re-run the repair and check:

```bash
python3 scripts/repair_registry.py   # rewrite path/sector/layout to match disk
python3 scripts/check_registry.py    # verify; exit 1 on any error
```

`check_registry.py` also warns about ticker pages on disk that no registry entry claims.
- **Sentiment Index** (`Investing/Wiki/Reference/Sentiment Index.md`) — social signal counts and recency by ticker.
- **Watchlist** (`Investing/Wiki/Reference/Watchlist.md`) — **the scope input for the daily pass.** Every ticker named in one of its tables gets scanned; a ticker absent from it is not watched daily (`--all` widens to the full registry). Core Holdings is owner-maintained and intentionally empty — positions are not inferable from scores. High Conviction / Drift Watch / Active Coverage are derived from each `analysis.md`.
- **Topics** (`Investing/Wiki/Reference/Topics.yaml`) — theme registry + discovery funnel. See above.
- **AI Buildout Stack** (`Investing/Wiki/Reference/AI Buildout Stack.md`) — canonical 12-layer taxonomy (Application → Critical Minerals), mapped word-for-word from the *AI Buildout Supply Chain* blueprint graphic, + 3 cross-cutting rails and the Edge & Physical AI deployment surface. Holds the machine-readable JSON that `/daily-dashboard` renders as the vertical stack map. Sub-box labels are canonical; `gap` boxes flag KB coverage gaps; `group` tags cluster boxes visually (no extra depth).
- **Dimension Map** (`Investing/Wiki/Reference/Dimension Map.md`) — sector registry, folder slugs, supply chain map status, and the legacy D1–D5 → layer crosswalk.
- **Ecosystem Interrelationships** (`Investing/Wiki/Reference/Ecosystem Interrelationships.md`) — cross-sector dependency graph. Source of truth for flow diagram rendering and multi-sector signal propagation.

## Taxonomy (12-Layer AI Buildout Stack)

The AI buildout is modeled as a **single vertical dependency stack** — 12 layers from Application (top) down to Critical Minerals (bedrock) — wrapped by 3 cross-cutting rails and capped by the Edge & Physical AI deployment surface, plus a Space & Comms connectivity rail. That rail is a wiki addition and is not in the blueprint. Each layer *runs on* the layer below it. The taxonomy is mapped **word-for-word from the *AI Buildout Supply Chain* blueprint graphic**. See `Investing/Wiki/Reference/AI Buildout Stack.md` for the authoritative layer definitions + the machine-readable JSON the dashboard consumes.

```
L01 Application              ← AI assistants · agentic platforms · enterprise SaaS · vertical apps
L02 AI Model                 ← foundation models · fine-tuned · inference serving · orchestration
L03 Software Infrastructure  ← ML frameworks · GPU kernels · training · orchestration · inference opt
L04 Cloud Infrastructure     ← hyperscalers · neoclouds · edge/inference · colocation
L05 Compute Hardware         ← training/inference GPUs · custom ASICs · server CPUs · networking ASICs
L06 Memory                   ← HBM · HBF · DRAM · NAND · LPDDR
L07 Interconnect             ← scale-up · scale-out · scale-across · components
L08 Advanced Packaging       ← CoWoS/SoIC · HBM stacking · FC-BGA · glass core · TIM
L09 Semiconductor Foundry    ← leading-edge · specialty/mature · silicon photonics · compound · OSAT
L10 Semiconductor Equipment  ← lithography (EUV/DUV/NIL) · deposition · etch · metrology · test
L11 Semiconductor Materials  ← wafers · SOI · InP/GaAs/SiC substrates · gases · photoresist
L12 Critical Minerals & Raw Elements  ← Si · Cu · Ga · In · Ge · Hf · Ta · Co · Li · rare earths (bedrock)

Cross-cutting rails:  Power Infrastructure (left, power in) · Thermal (right, heat out) · Security (right, wraps)
Deployment surface:   Edge & Physical AI (right) — physical-world deployment + parallel-compute paradigms
```

**Word-for-word + gaps:** sub-box labels are canonical (verbatim from the graphic). Where the blueprint names a category the KB doesn't cover yet, the sub-box is a `gap` (renders "unmapped") — a coverage queue, now tracked as `gaps:` in `Topics.yaml`. Intra-layer `group` tags (e.g. L07 Scale-Up/Out/Across, L10 Lithography) are visual bands, not a third drill-down level.

**Sectors → layers:** the 11 sector folders are unchanged — they remain the physical home of each ticker (keyed in `Monitor Registry.yaml`). Layers are the canonical *organizing/navigation* structure; each non-gap layer sub-box maps to one `(sector, tier)`. The legacy **D1–D5 dimension codes are superseded** but crosswalk cleanly to layers — see `Dimension Map.md`, which now holds the sector registry + slug↔display-name mapping + the D1–D5 → layer crosswalk.

## Notes

- All skills are append-only on existing content (YAML arrays, markdown tables, log sections). Never rewrite or delete existing entries.
- Foreign-listed tickers (SIVE, POET) are not SEC filers — `cik: null` in facts.md; skip EDGAR steps.
- `ingest-sentiment` uses the Obsidian MCP tools if available; falls back to Read/Write otherwise.
- Stub ticker pages (social mentions only, not in Monitor Registry.yaml) are invisible to every skill until registered — `scripts/check_registry.py` lists them. Run `/track TICKER` to register one.
- **Migration is no longer the goal.** 80 legacy single-file pages sit alongside 35 three-layer folders; finishing the migration is not planned. Three layers are for names actually held — `layout:` in the registry says which shape a ticker has, and skills branch on it.
