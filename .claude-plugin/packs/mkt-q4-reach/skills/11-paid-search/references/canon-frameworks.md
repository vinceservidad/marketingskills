# Canon Frameworks: `11-paid-search`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Quality Score and Ad Rank Relevance Optimization

- **Source:** Eric Veach (Google Ads auction architecture; verify current Ad Rank and Quality Score mechanics in official Google Ads documentation before stating specifics as current)
- **Core rule / steps / formula:**

In Google's generalized second-price auction architecture, Ad Rank combines bid, ad quality (expected CTR, ad relevance, and landing page experience), auction competitiveness, search context, and expected impact of assets and ad formats. Directionally, improving ad and landing-page relevance raises Ad Rank and reduces the bid needed to hold a given position relative to the next eligible competitor, lowering CPC and improving impression share without raising bids (do not invent fixed cent increments or universal CPC multipliers; verify current auction-pricing mechanics in Google Ads Help and measure actual CPC changes in the account).
Audit the three Quality Score diagnostic components at keyword level (treating Quality Score as a directional diagnostic, never the business outcome):
1. **Expected CTR:** Tighter ad-group theming plus stronger offer hook in Headline 1.
2. **Ad Relevance:** Mirror exact query intent in ad copy.
3. **Landing Page Experience:** Fast mobile load plus exact message match above the fold.
Fix 'Below Average' components before raising bids.

- **When to use:** Auditing high-CPC Google Search campaigns where Impression Share is lost to Rank or CPCs are inflating.
- **Failure mode:** Raising max CPC bids on low Quality Score keywords (with 'Below Average' components) instead of fixing ad and landing-page relevance, inflating CPCs without resolving the underlying relevance drag.

## 2. 80/20 Search-Term Isolation and Negative-Keyword Hygiene

- **Source:** Perry Marshall, *Ultimate Guide to Google Ads*
- **Core rule / steps / formula:**

Apply fractal 80/20 economics to search campaigns as a directional Pareto heuristic (a small share of search terms typically drives most conversions while a long tail bleeds spend; always measure the actual split in the account with `sum_by.py`) on a weekly cadence:
1. Export the Search Terms Report.
2. Add non-converting and irrelevant intent terms as exact or phrase negatives immediately.
3. 'Peel and Stick' top-converting search terms into dedicated exact-match ad groups with tailored ad copy and landing pages.
4. Use 'Rack-the-Shotgun' qualifiers (price, B2B-only, minimum order) right in ad copy to repel unqualified clicks before paying for them.

- **When to use:** Auditing wasted spend in Google or Bing Search campaigns, especially accounts running Broad or Phrase match or bloated keyword lists.
- **Failure mode:** Over-segmenting low-volume accounts into tiny SKAGs that starve Smart Bidding of conversion data, or failing to add negatives on broad match.

## 3. PPC Automation Layering (Human Guardrails + Value-Based Bidding)

- **Source:** Frederick Vallaeys, *Unlevel the Playing Field*
- **Core rule / steps / formula:**

Stop fighting platform ML on micro-bids; deploy a three-layer architecture:
1. **Platform AI layer:** Handles real-time auction-time bidding (tROAS / tCPA).
2. **Business-Data Input layer:** Feeds accurate offline conversion values (margin-adjusted revenue or qualified SQL value, not raw form fills).
3. **Human Automation-Layering guardrails:** Runs automated scripts and rules for anomaly detection (spend spikes, broken URLs, CPA jumps, search-term drift) and strategic budget allocation.

- **When to use:** Managing modern Google Ads Smart Bidding accounts where manual CPC is obsolete but unmonitored automation wastes spend.
- **Failure mode:** Handing Smart Bidding raw, unqualified lead events with zero monitoring guardrails, causing Google AI to optimize for cheap spam leads.
