#!/usr/bin/env python3
"""Guard tests for watchlist_refresh_fetch.py — no network, no model tokens.

The failure these cover is the one that hid for seven weeks: every fetch broke,
the script wrote a well-formed digest with zero headlines and exited 0, so
nothing anywhere said the pipeline was dead. Providers are injected here so the
guards are tested deterministically instead of by poking at live hosts.

Usage: python3 scripts/test_watchlist_fetch.py
"""
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import watchlist_refresh_fetch as w  # noqa: E402

GOOD_DIGEST = {"tickers": [{"ticker": "NVDA", "headlines": [{"t": "old news"}]}]}

RSS_TWO_ITEMS = """<rss><channel>
<item><title>Humanoid robot maker (NASDAQ: FIGR) ships units</title>
<source>Test Wire</source><pubDate>%s</pubDate></item>
<item><title>HBM4 capacity sold out through next year</title>
<source>Test Wire</source><pubDate>%s</pubDate></item>
</channel></rss>""" % (((__import__("email.utils", fromlist=["x"])
                         .format_datetime(__import__("datetime")
                                          .datetime.now(__import__("datetime").timezone.utc))),) * 2)


def item(title, kind="news", url=None):
    return {"t": title, "src": "Test", "d": "2026-08-23", "kind": kind, "url": url}


class GuardTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp()
        self.digest = os.path.join(self.tmp, "digest.json")
        self._saved = dict(w.PROVIDERS)
        # Keep each test's seen-cache isolated from the real one.
        self._state = w.STATE_PATH
        w.STATE_PATH = os.path.join(self.tmp, "state.json")
        # Catalysts are on by default: give each test a fresh (today) cache so
        # nothing reaches EDGAR or the Fed, and never touch the real calendar.
        self._ccache, self._ecal = w.CATALYST_CACHE_PATH, w.EARNINGS_CAL
        w.CATALYST_CACHE_PATH = os.path.join(self.tmp, "catalyst-cache.json")
        w.EARNINGS_CAL = os.path.join(self.tmp, "earnings.json")
        with open(w.CATALYST_CACHE_PATH, "w") as f:
            json.dump({"fetched": __import__("datetime").date.today().isoformat(),
                       "fomc": [], "earnings_history": {}}, f)

    def tearDown(self):
        w.PROVIDERS.clear()
        w.PROVIDERS.update(self._saved)
        w.STATE_PATH = self._state
        w.CATALYST_CACHE_PATH, w.EARNINGS_CAL = self._ccache, self._ecal

    def write_good_digest(self):
        with open(self.digest, "w") as f:
            json.dump(GOOD_DIGEST, f)

    def run_fetch(self, provider):
        w.PROVIDERS.clear()
        w.PROVIDERS["test"] = provider
        return w.main(["--tickers", "NVDA,CRDO", "--providers", "test",
                       "--no-topics", "--no-macro", "--output", self.digest])

    def digest_tickers(self):
        with open(self.digest) as f:
            return json.load(f)["tickers"]

    def test_every_fetch_failing_exits_nonzero(self):
        def boom(entry, hours):
            raise OSError("tunnel refused")
        self.assertEqual(self.run_fetch(boom), 1)

    def test_every_fetch_failing_preserves_existing_digest(self):
        self.write_good_digest()

        def boom(entry, hours):
            raise OSError("tunnel refused")
        self.run_fetch(boom)
        self.assertEqual(self.digest_tickers(), GOOD_DIGEST["tickers"],
                         "a failed run overwrote a good digest")

    def test_silent_provider_returning_nothing_is_caught(self):
        """A provider answering 200 with zero items is the dangerous failure —
        no exception, no error entry, just a silently empty digest."""
        self.write_good_digest()
        self.assertEqual(self.run_fetch(lambda entry, hours: []), 1)
        self.assertEqual(self.digest_tickers(), GOOD_DIGEST["tickers"])

    def test_healthy_run_writes_and_exits_zero(self):
        rc = self.run_fetch(lambda entry, hours: [item("real headline about " + entry["ticker"])])
        self.assertEqual(rc, 0)
        self.assertTrue(self.digest_tickers())

    def test_quiet_day_with_no_prior_digest_still_writes(self):
        """Nothing new and nothing to lose is a normal outcome, not a failure."""
        self.assertEqual(self.run_fetch(lambda entry, hours: [item("x")]), 0)
        # second run: same items, all now in the seen cache -> no new content
        rc = self.run_fetch(lambda entry, hours: [item("x")])
        self.assertEqual(rc, 0)

    def test_one_provider_dead_other_alive_still_writes_but_warns(self):
        """Degrade, don't die — the reason there is more than one provider."""
        w.PROVIDERS.clear()
        w.PROVIDERS["alive"] = lambda entry, hours: [item("live " + entry["ticker"])]

        def boom(entry, hours):
            raise OSError("blocked")
        w.PROVIDERS["dead"] = boom
        rc = w.main(["--tickers", "NVDA", "--providers", "alive,dead",
                     "--no-topics", "--no-macro", "--output", self.digest])
        self.assertEqual(rc, 1, "a dead provider must be reported in the exit status")
        self.assertTrue(self.digest_tickers(), "live provider's items must still be written")

    def test_filings_are_ranked_above_news(self):
        def mixed(entry, hours):
            return [item("a headline"), item("8-K", kind="filing", url="u1")]
        self.run_fetch(mixed)
        first = self.digest_tickers()[0]["headlines"][0]
        self.assertEqual(first["kind"], "filing")

    def test_distinct_filings_sharing_a_title_are_not_deduped(self):
        """Every 8-K is titled '8-K'. Keying on text alone would hide all but one."""
        def two_8ks(entry, hours):
            return [item("8-K", kind="filing", url="accession-1"),
                    item("8-K", kind="filing", url="accession-2")]
        self.run_fetch(two_8ks)
        self.assertEqual(len(self.digest_tickers()[0]["headlines"]), 2)

    def test_topic_pass_records_hits_and_gaps(self):
        """Topics run off the same RSS host, so fetch_url is stubbed to stay offline."""
        saved = w.fetch_url
        w.fetch_url = lambda url, **kw: RSS_TWO_ITEMS
        try:
            w.PROVIDERS.clear()
            w.PROVIDERS["test"] = lambda entry, hours: []
            w.main(["--tickers", "NVDA", "--providers", "test", "--output", self.digest])
        finally:
            w.fetch_url = saved
        with open(self.digest) as f:
            topics = json.load(f)["topics"]
        self.assertTrue(topics, "topic pass produced nothing")
        self.assertTrue(any(t["gaps"] for t in topics),
                        "gaps must survive into the digest — they are the onboarding queue")

    def test_discovery_only_accepts_exchange_tagged_tickers(self):
        """Bare capitalised words (AI, CEO, US) must not become candidates."""
        items = [{"t": "AI startup CEO says US demand is strong"},
                 {"t": "Figure AI rival (NASDAQ: FIGR) raises a round"},
                 {"t": "Another story about (NYSE: XYZ) and NVDA"}]
        found = {d["ticker"] for d in w.discover_tickers(items, known={"NVDA"})}
        self.assertEqual(found, {"FIGR", "XYZ"})

    def test_discovery_skips_already_tracked_tickers(self):
        items = [{"t": "Report on (NASDAQ: NVDA) supply"}]
        self.assertEqual(w.discover_tickers(items, known={"NVDA"}), [])

    def test_topic_query_keeps_inner_quotes(self):
        """A query like '\"HBM\" OR \"HBM4\"' loses its phrase grouping if both
        quote characters get stripped — which silently widens every search."""
        topics = w.parse_topics(w.TOPICS)
        hbm = next(t for t in topics if t["id"] == "hbm-supply")
        self.assertIn('"HBM"', hbm["query"])

    def test_every_topic_ticker_is_registered(self):
        """A topic naming an unregistered ticker cannot be resolved to a folder."""
        known = {e["ticker"] for e in w.parse_registry(w.REGISTRY)}
        for topic in w.parse_topics(w.TOPICS):
            for t in topic["tickers"]:
                self.assertIn(t, known,
                              "topic %s lists unregistered ticker %s (use gaps:)"
                              % (topic["id"], t))

    def test_drift_index_covers_quiet_tickers(self):
        """A drift flag that only shows up when a ticker had news is useless for
        scanning, so drift must be emitted for every scanned ticker."""
        saved = w.extract_thesis
        w.extract_thesis = lambda folder: ("a thesis", "Drifting — made up for the test")
        try:
            # NVDA gets an item, CRDO stays quiet; both must appear in drift_index.
            self.run_fetch(lambda entry, hours:
                           [item("headline")] if entry["ticker"] == "NVDA" else [])
        finally:
            w.extract_thesis = saved
        with open(self.digest) as f:
            digest = json.load(f)
        self.assertEqual(sorted(digest["drift_index"]), ["CRDO", "NVDA"])
        self.assertEqual([t["ticker"] for t in digest["tickers"]], ["NVDA"])

    def test_edgar_window_has_a_floor_below_the_news_window(self):
        """EDGAR's cutoff is date-granular, so the default 36h news window can
        cover barely one calendar day and silently drop filings."""
        seen = {}
        saved = w.fetch_url
        w.fetch_url = lambda url, **kw: (seen.setdefault('url', url), '<feed></feed>')[1]
        try:
            w.parse_edgar_atom = lambda xml, hours: seen.setdefault('hours', hours) and []
            w.provider_edgar({'ticker': 'NVDA', 'cik': '0001045810'}, 36)
        finally:
            w.fetch_url = saved
        self.assertGreaterEqual(seen.get('hours', 0), 96,
                                'filings must look back further than headlines')

    # ---- impact scoring -------------------------------------------------
    # Real headlines from the feed. The false positives below all shipped in a
    # first draft, so they stay as regression guards.
    def test_impact_ranks_structural_news_above_noise(self):
        cases = [
            ("Amazon's stock slips as the FTC alleges billions in hidden ad fees", "regulatory"),
            ("AeroVironment Pockets $51M Army Contract", "deal"),
            ("Nvidia Stock Up 1.5% as $20 Billion Buyback Represents 0.4% of Market Cap", "capital"),
            ("Palo Alto Networks Q4 earnings face a higher bar", "earnings"),
            ("Arista Networks initiated with a Buy at Deutsche Bank", "analyst"),
        ]
        for title, tag in cases:
            sc, got = w.score_impact({"t": title, "kind": "news"})
            self.assertEqual(got, tag, title)
            self.assertGreaterEqual(sc, 40, title)

    def test_impact_sinks_formulaic_filler(self):
        for title, tag in [
            ("Royal London Asset Management Ltd. Purchases 62,892 Shares of SoFi", "ownership"),
            ("Rational Advisors Inc. Decreases Stake in Advanced Micro Devices", "ownership"),
            ("AMD Options Spot-On: On August 31st, 354.77K Contracts Were Traded", "options"),
            ("Amazon.com Inc Stock (AMZN) Moved Down by 3.06% on Aug 31", "pricemove"),
            ("Japan, South Korea Stocks Open Lower and Extend Losses; Kospi drops", "roundup"),
        ]:
            sc, got = w.score_impact({"t": title, "kind": "news"})
            self.assertEqual(got, tag, title)
            self.assertEqual(w.impact_tier(sc), "low", title)

    def test_impact_does_not_promote_clickbait_or_13f_as_deals(self):
        """'to buy' and a bare 'acquires' matched 'A $31 Billion Reason to Buy'
        and 'Acquires Shares of 5,871', ranking both as major deals."""
        for title in ["A $31 Billion Reason to Buy Sandisk Stock Now",
                      "CEO Lip-Bu Tan Just Gave 12 Million Reasons to Buy Intel Stock",
                      "Analysts Expect Nvidia Stock to Soar 47%, But You Shouldn't Rush to Buy"]:
            sc, tag = w.score_impact({"t": title, "kind": "news"})
            self.assertNotEqual(tag, "deal", title)
        sc, tag = w.score_impact(
            {"t": "Old North State Trust LLC Acquires Shares of 5,871 AMD", "kind": "news"})
        self.assertEqual(tag, "ownership")

    def test_analyst_price_target_is_not_company_guidance(self):
        """'Raises Target Price' is an analyst action; putting 'target' in the
        guidance pattern ranked broker notes alongside a real guidance change."""
        sc, tag = w.score_impact(
            {"t": "Scotiabank Maintains Palo Alto Networks With Buy Rating, Raises Target Price to $250",
             "kind": "news"})
        self.assertEqual(tag, "analyst")
        sc2, tag2 = w.score_impact(
            {"t": "Arista Networks Is Still a Buy After a Third Guidance Hike?", "kind": "news"})
        self.assertEqual(tag2, "guidance")
        self.assertGreater(sc2, sc)

    def test_price_recap_is_not_a_product_launch(self):
        """'Key Drivers Unveiled' made a percent-move recap look like a launch."""
        sc, tag = w.score_impact(
            {"t": "SanDisk Stock (SNDK) Moved Up by 3.37% on Aug 31: Key Drivers Unveiled",
             "kind": "news"})
        self.assertEqual(w.impact_tier(sc), "low")

    def test_material_filings_outrank_headlines(self):
        f, _ = w.score_impact({"t": "8-K — Current report (items 1.01, 2.03)", "kind": "filing"})
        best_news = max(sc for sc, _ in
                        (w.score_impact({"t": t, "kind": "news"}) for t in
                         ["FTC sues Amazon", "Company awarded a contract", "raises full-year guidance"]))
        self.assertGreater(f, best_news)

    def test_routine_paperwork_does_not_rank_as_a_filing(self):
        """Form 4s, 144s and N-PX reports arrive constantly. Ranking them as
        "a filing" put proxy-voting records above real news and let three of
        them consume a ticker's entire per-ticker allowance."""
        for title in ["N-PX — Annual Report of proxy voting record",
                      "144 — Report of proposed sale of securities",
                      "4 — Statement of changes in beneficial ownership of securities"]:
            sc, _ = w.score_impact({"t": title, "kind": "filing"})
            self.assertEqual(w.impact_tier(sc), "low", title)
        material, _ = w.score_impact({"t": "8-K — Current report", "kind": "filing"})
        routine, _ = w.score_impact({"t": "4 — Statement of changes", "kind": "filing"})
        self.assertGreater(material, routine)

    def test_routine_filings_do_not_crowd_out_news(self):
        """Three Form 4s used to take three of a ticker's five slots purely for
        being filings, pushing real headlines out of the digest entirely."""
        def mixed(entry, hours):
            return ([item("4 — Statement of changes in beneficial ownership",
                          kind="filing", url="f%d" % i) for i in range(3)]
                    + [item("Company awarded a $500M supply contract"),
                       item("FTC opens an antitrust investigation"),
                       item("raises full-year guidance")])
        self.run_fetch(mixed)
        kept = [h["t"] for h in self.digest_tickers()[0]["headlines"]]
        self.assertNotIn("4 — Statement of changes in beneficial ownership", kept[:3],
                         "routine filings displaced real news: %r" % kept)

    def test_unknown_provider_name_is_rejected(self):
        with self.assertRaises(SystemExit):
            w.main(["--tickers", "NVDA", "--providers", "nope", "--no-topics",
                    "--output", self.digest])

    # ---- macro drivers ----------------------------------------------------

    def test_every_macro_sector_is_a_real_sector(self):
        """A misspelt sector silently drops out of the pressure score."""
        drivers = w.parse_macro(w.MACRO)
        self.assertTrue(drivers, "Macro Drivers.yaml parsed to nothing")
        for d in drivers:
            self.assertTrue(d["sectors"], "driver %s pushes on no sector" % d["id"])
            for s in d["sectors"]:
                self.assertIn(s.lstrip("-"), w.SECTORS,
                              "driver %s names unknown sector %r" % (d["id"], s))
            self.assertIn(d["status"], w.MACRO_STATUS_SCORE,
                          "driver %s has invalid status %r" % (d["id"], d["status"]))

    def test_macro_query_keeps_inner_quotes(self):
        rates = next(d for d in w.parse_macro(w.MACRO) if d["id"] == "rates")
        self.assertIn('"Federal Reserve"', rates["query"])

    def test_sector_pressure_respects_inversion(self):
        drivers = [{"id": "oil", "status": "headwind", "sectors": ["Industrials", "-Energy"]},
                   {"id": "rates", "status": "tailwind", "sectors": ["Industrials"]},
                   {"id": "x", "status": "unrated", "sectors": ["Utilities"]}]
        p = w.sector_pressure(drivers)
        self.assertEqual(p["Energy"]["score"], 1, "an inverted headwind must help")
        self.assertEqual(p["Industrials"]["score"], 0, "opposing drivers must net out")
        self.assertEqual(len(p["Industrials"]["drivers"]), 2)
        self.assertEqual(p["Utilities"]["score"], 0, "unrated must not push")
        self.assertEqual(sorted(p), sorted(w.SECTORS), "every sector must be present")

    def test_macro_pass_lists_every_driver_and_never_counts_as_content(self):
        """All drivers appear (the dashboard shows the whole backdrop), and macro
        hits alone must not let a dead ticker pass overwrite a good digest."""
        self.write_good_digest()
        saved = w.fetch_url
        w.fetch_url = lambda url, **kw: RSS_TWO_ITEMS
        try:
            w.PROVIDERS.clear()
            w.PROVIDERS["test"] = lambda entry, hours: []
            rc = w.main(["--tickers", "NVDA", "--providers", "test", "--no-topics",
                         "--output", self.digest])
        finally:
            w.fetch_url = saved
        self.assertEqual(rc, 1)
        self.assertEqual(self.digest_tickers(), GOOD_DIGEST["tickers"])

        os.remove(self.digest)
        w.fetch_url = lambda url, **kw: RSS_TWO_ITEMS
        try:
            w.STATE_PATH = os.path.join(self.tmp, "state2.json")
            w.main(["--tickers", "NVDA", "--providers", "test", "--no-topics",
                    "--output", self.digest])
        finally:
            w.fetch_url = saved
        with open(self.digest) as f:
            digest = json.load(f)
        self.assertEqual(len(digest["macro"]), len(w.parse_macro(w.MACRO)))
        self.assertTrue(any(m["headlines"] for m in digest["macro"]))
        self.assertEqual(sorted(digest["sector_pressure"]), sorted(w.SECTORS))

    # ---- theme map (step 2) -----------------------------------------------

    def test_theme_map_uses_real_sectors_and_drivers(self):
        rows = w.parse_theme_map(w.THEME_MAP)
        self.assertTrue(rows, "Theme Map.yaml parsed to nothing")
        driver_ids = {d["id"] for d in w.parse_macro(w.MACRO)}
        for r in rows:
            where = "%s/%s" % (r["theme"], r["layer"])
            self.assertTrue(r["sectors"], "%s maps to no sector" % where)
            for s in r["sectors"]:
                self.assertIn(s, w.SECTORS, "%s names unknown sector %r" % (where, s))
            for d in r["drivers"]:
                self.assertIn(d.lstrip("-"), driver_ids,
                              "%s names unknown driver %r" % (where, d))

    def test_theme_map_matches_dashboard_stacks(self):
        """A layer missing from the dashboard (or vice versa) renders no tint,
        silently — the same failure mode as a digest-schema drift."""
        html_path = os.path.join(w.REPO_ROOT, "Investing", "Output", "Dashboard", "index.html")
        with open(html_path, encoding="utf-8") as f:
            html = f.read()
        import re
        stacks = {}
        keys = [(m.group(1), m.start()) for m in re.finditer(r'^"([a-z-]+)":\{"label"', html, re.M)]
        for i, (key, start) in enumerate(keys):
            end = keys[i + 1][1] if i + 1 < len(keys) else len(html)
            body = html[start:end]
            layers = set(re.findall(r'\{"num":"(\d+)","name"', body))
            rails = set(re.findall(r'\{"id":"([a-z]+)","side"', body))
            stacks[key] = layers | rails
        mapped = {}
        for r in w.parse_theme_map(w.THEME_MAP):
            self.assertIn(r["theme"], stacks, "theme %r is not a dashboard stack" % r["theme"])
            self.assertIn(r["layer"], stacks[r["theme"]],
                          "%s/%s is not on the dashboard" % (r["theme"], r["layer"]))
            mapped.setdefault(r["theme"], set()).add(r["layer"])
        for key, layers in stacks.items():
            self.assertEqual(layers - mapped.get(key, set()), set(),
                             "stack %s has layers with no theme mapping" % key)

    def test_layer_pressure_combines_sector_mean_and_direct_drivers(self):
        drivers = [{"id": "china-tech", "status": "headwind", "sectors": ["Information Technology"]},
                   {"id": "rates", "status": "tailwind", "sectors": ["Materials"]}]
        rows = [{"theme": "t", "layer": "10", "sectors": ["Information Technology"],
                 "drivers": ["china-tech"]},
                {"theme": "t", "layer": "12", "sectors": ["Materials", "Information Technology"],
                 "drivers": ["-china-tech"]}]
        lp = w.layer_pressure(rows, drivers)["t"]
        self.assertEqual(lp["10"]["score"], -2, "IT −1 plus a direct headwind")
        self.assertEqual(lp["12"]["sector_part"], 0.0, "mean of Materials +1 and IT −1")
        self.assertEqual(lp["12"]["score"], 1, "an inverted direct headwind must help")
        self.assertEqual(lp["12"]["drivers"], [{"id": "china-tech", "effect": 1}])

    # ---- step 3: pillars, catalysts, attention ---------------------------

    def test_parse_pillars_reads_the_table_and_classifies_status(self):
        folder = os.path.join(self.tmp, "TICK")
        os.makedirs(folder)
        with open(os.path.join(folder, "analysis.md"), "w", encoding="utf-8") as f:
            f.write("## One-Line Thesis\nx\n\n## Thesis Pillars\n_note_\n\n"
                    "| Pillar | Status | Trend | Last evidence |\n|---|---|---|---|\n"
                    "| Demand | On track | ↑ | sold out |\n| Pricing | At risk | ↓ | contracts −5% |\n"
                    "| Share | Behind | → | lost a socket |\n\n---\n\n## Scoring Summary\n| a | b |\n")
        ps = w.parse_pillars(folder)
        self.assertEqual([p["name"] for p in ps], ["Demand", "Pricing", "Share"],
                         "must stop at the section end, not read the next table")
        self.assertEqual([p["state"] for p in ps], ["ok", "risk", "behind"])
        self.assertEqual(w.parse_pillars(self.tmp), [])

    def test_ticker_layer_follows_the_folder(self):
        self.assertEqual(w.ticker_layer("Investing/Wiki/Sectors/L06 Memory/HBM/MU"), ("ai-buildout", "06"))
        self.assertEqual(w.ticker_layer("Investing\\Wiki\\Sectors\\Security\\X\\CRWD"), ("ai-buildout", "security"))
        self.assertEqual(w.ticker_layer("Investing/Wiki/Sectors/Other/Z.md"), (None, None))

    def test_estimate_next_earnings(self):
        from datetime import date
        past = ["2025-03-20", "2025-06-25", "2025-09-23", "2025-12-17",
                "2026-03-18", "2026-06-24", "2026-09-30", "2026-12-17"]
        d, basis = w.estimate_next_earnings(past, date(2026, 12, 18))
        self.assertEqual(d, "2027-03-17", "Dec 2026 is already reported; next is Mar 2026 + 52w")
        self.assertIn("52 weeks", basis)
        self.assertEqual(w.estimate_next_earnings(["2021-03-03"], date(2026, 12, 18)), (None, None),
                         "a stale history means a wrong filer — say unknown, do not guess")
        d, basis = w.estimate_next_earnings(["2026-10-01"], date(2026, 12, 18))
        self.assertEqual(d, "2026-12-31")
        self.assertIn("quarters", basis)

    def test_announced_earnings_date(self):
        from datetime import date
        t = date(2026, 12, 18)
        self.assertEqual(w.announced_earnings_date(
            "Micron to Report Second Quarter Results on March 18", t), "2027-03-18")
        self.assertEqual(w.announced_earnings_date(
            "Intel will announce fourth-quarter 2026 earnings on Thursday, Jan. 22, 2027", t), "2027-01-22")
        self.assertIsNone(w.announced_earnings_date("Micron results beat on March 18", t))
        self.assertIsNone(w.announced_earnings_date("X to report results on Dec 1", t),
                          "a date already past rolls to next year, beyond 120 days — a misread")

    def test_parse_fomc_takes_the_decision_day_and_projection_flag(self):
        page = ('<a id="1">2027 FOMC Meetings</a>'
                '<div class="fomc-meeting__month x"><strong>January</strong></div>'
                '<div class="fomc-meeting__date y">26-27</div>'
                '<div class="fomc-meeting__month x"><strong>April/May</strong></div>'
                '<div class="fomc-meeting__date y">30-1*</div>')
        self.assertEqual(w.parse_fomc(page), [{"date": "2027-01-27", "sep": False},
                                              {"date": "2027-05-01", "sep": True}])

    def test_jobs_report_dates_follow_the_bls_rule(self):
        from datetime import date
        self.assertEqual(w.jobs_report_dates(date(2026, 12, 1), date(2027, 2, 28)),
                         ["2026-12-04", "2027-01-08", "2027-02-05"],
                         "Jan 1 2027 is a holiday, so that release moves a week")

    def test_announced_date_beats_estimate_and_survives_a_rebuild(self):
        from datetime import date
        t = date(2026, 12, 18)
        entries = [{"ticker": "MU", "company": "Micron", "sector": "Memory"}]
        cache = {"earnings_history": {"MU": ["2026-03-18", "2026-12-17"]}}
        cal = w.build_earnings_calendar(entries, cache, [], t)
        self.assertEqual(cal[0]["confidence"], "estimated")
        changed = w.apply_announcements(cal, [{"ticker": "MU", "headlines": [
            {"t": "Micron to report fiscal Q2 results on March 19"}]}], t)
        self.assertEqual((changed, cal[0]["next_earnings"], cal[0]["confidence"]),
                         (["MU"], "2027-03-19", "announced"))
        again = w.build_earnings_calendar(entries, cache, cal, t)
        self.assertEqual(again[0]["next_earnings"], "2027-03-19")

    def test_attention_ranks_risk_and_imminent_events_first(self):
        from datetime import date
        t = date(2026, 12, 18)
        entries = [{"ticker": "A", "path": "Investing/Wiki/Sectors/L06 Memory/HBM/A"},
                   {"ticker": "B", "path": "Investing/Wiki/Sectors/L06 Memory/HBM/B"}]
        pillars = {"A": [{"state": "ok"}, {"state": "ok"}],
                   "B": [{"state": "risk"}, {"state": "ok"}]}
        events = [{"ticker": "A", "date": "2026-12-22", "label": "A earnings", "confidence": "estimated"}]
        lp = {"ai-buildout": {"06": {"score": -4}}}
        rows = w.attention_list(entries, pillars, {"B": "Drifting (12-01) — pricing"}, events, lp, t)
        self.assertEqual([r["ticker"] for r in rows], ["B", "A"])
        self.assertEqual(rows[0]["score"], 2 + 2 + 1)
        self.assertIn("thesis drifting", rows[0]["reasons"])
        self.assertEqual(rows[1]["score"], 2 + 1)
        self.assertEqual(rows[1]["health"], 1.0)

    def test_mismatch_flags(self):
        """Each funnel layer's verdict is compared; disagreements are flagged."""
        def row(t, ok, behind, risk, layer="05"):
            n = ok + behind + risk
            return {"ticker": t, "theme": "ai-buildout", "layer": layer,
                    "pillars": {"ok": ok, "behind": behind, "risk": risk, "unknown": 0},
                    "health": round((ok - risk) / n, 2) if n else None}
        rows = [row("OT", 3, 0, 1), row("HALF", 2, 2, 0), row("STALE", 3, 0, 0),
                row("P1", 4, 0, 0), row("P2", 4, 0, 0),
                row("TIDE", 3, 0, 0, "10"), row("OWN", 2, 0, 1, "12"), row("NONE", 0, 0, 0)]
        drift = {"OT": "On track — fine", "HALF": "On track", "STALE": "Drifting (12-01) — x",
                 "OWN": "Drifting — x"}
        lp = {"ai-buildout": {"05": {"score": -2}, "10": {"score": -3}, "12": {"score": 2}}}
        w.add_mismatches(rows, drift, lp)
        kinds = {r["ticker"]: sorted(m["kind"] for m in r["mismatches"]) for r in rows}
        self.assertEqual(kinds["OT"], ["drift_vs_pillars", "peer_laggard"])
        self.assertEqual(kinds["HALF"], ["drift_vs_pillars", "peer_laggard"])
        self.assertEqual(kinds["STALE"], ["pillars_vs_drift"])
        self.assertEqual(kinds["P1"], [])
        self.assertEqual(kinds["TIDE"], ["against_macro"])
        self.assertEqual(kinds["OWN"], ["company_specific"])
        self.assertEqual(kinds["NONE"], [], "no pillars, nothing to compare")

    def test_mismatches_ride_on_attention_rows(self):
        from datetime import date
        rows = w.attention_list([{"ticker": "A", "path": "Investing/Wiki/Sectors/L06 Memory/HBM/A"}],
                                {"A": [{"state": "risk"}]}, {"A": "On track"}, [], {}, date(2026, 12, 18))
        self.assertEqual([m["kind"] for m in rows[0]["mismatches"]], ["drift_vs_pillars"])
        self.assertEqual(rows[0]["score"], 2, "flags explain; they never add points")

    def test_layer_pressure_keeps_unrated_links(self):
        rows = [{"theme": "ai-buildout", "layer": "04", "name": "Cloud",
                 "sectors": ["Real Estate"], "drivers": ["ai-capex", "-rates"]}]
        drivers = [{"id": "ai-capex", "status": "unrated", "sectors": []},
                   {"id": "rates", "status": "headwind", "sectors": []}]
        p = w.layer_pressure(rows, drivers)["ai-buildout"]["04"]
        self.assertEqual(p["links"], ["ai-capex", "-rates"])
        self.assertEqual(p["drivers"], [{"id": "rates", "effect": 1}])

    def test_catalyst_failure_never_marks_a_ticker_failed(self):
        """A dead Fed page or EDGAR timeout must not block or poison the digest."""
        saved = w.fetch_url

        def boom(url, **kw):
            raise OSError("host down")
        w.fetch_url = boom
        try:
            w.PROVIDERS.clear()
            w.PROVIDERS["test"] = lambda entry, hours: [item("NVDA wins a new contract")]
            rc = w.main(["--tickers", "NVDA", "--providers", "test", "--no-topics",
                         "--no-macro", "--refresh-catalysts", "--output", self.digest])
        finally:
            w.fetch_url = saved
        self.assertEqual(rc, 0)
        with open(self.digest) as f:
            digest = json.load(f)
        self.assertEqual(digest["errors"], [])
        self.assertTrue(digest["catalyst_stats"]["errors"])
        for key in ("pillar_index", "catalysts", "attention"):
            self.assertIn(key, digest)
        self.assertFalse(os.path.exists(w.EARNINGS_CAL),
                         "a test digest path must never rewrite the real calendar")

    def test_sync_macro_updates_ratings_and_keeps_headlines(self):
        yaml_path = os.path.join(self.tmp, "macro.yaml")
        with open(yaml_path, "w", encoding="utf-8") as f:
            f.write("drivers:\n  - id: rates\n    label: \"Rates\"\n"
                    "    query: 'Fed'\n    sectors: [Utilities]\n    status: tailwind\n"
                    "    note: \"cut priced in\"\n")
        with open(self.digest, "w") as f:
            json.dump({"tickers": [], "macro": [{"id": "rates", "status": "unrated",
                                                 "headlines": [{"t": "Fed holds"}]}]}, f)
        self.assertEqual(w.sync_macro(self.digest, yaml_path), 0)
        with open(self.digest) as f:
            digest = json.load(f)
        self.assertEqual(digest["macro"][0]["status"], "tailwind")
        self.assertEqual(digest["macro"][0]["headlines"], [{"t": "Fed holds"}])
        self.assertEqual(digest["sector_pressure"]["Utilities"]["score"], 1)

    def test_sync_rereads_pillars_and_rebuilds_attention(self):
        """/brief edits pillar rows after the fetch; the sync must pick them up
        (NVDA's real analysis.md carries a Thesis Pillars table)."""
        with open(self.digest, "w") as f:
            json.dump({"tickers": [], "scope": ["NVDA"], "macro": []}, f)
        self.assertEqual(w.sync_macro(self.digest), 0)
        with open(self.digest) as f:
            digest = json.load(f)
        self.assertIn("NVDA", digest["pillar_index"])
        self.assertEqual([r["ticker"] for r in digest["attention"]], ["NVDA"])
        self.assertTrue(all(e["kind"] == "macro" for e in digest["catalysts"]),
                        "empty earnings history → only the computed macro dates")


if __name__ == "__main__":
    unittest.main(verbosity=2)
