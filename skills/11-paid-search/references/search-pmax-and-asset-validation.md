# Paid Search Alignment, Performance Max, AI Max and Asset Validation

Use when designing or auditing Search, Performance Max, AI Max, or responsive Search assets. Treat all platform defaults, eligibility limits, and UI names as high-change platform facts to verify against official docs or the live account (*to confirm*).

## 1. Search outcome alignment chain

Verify every link in order before altering bids or keywords:

`business outcome -> qualified conversion action -> Primary/Secondary goal status -> value basis -> bid strategy -> eligible keywords & negatives -> search terms -> ad promise -> landing page`

- Quality Score, Ad Strength, CTR, and raw form-fill conversions are diagnostics, never commercial outcomes.
- Keep brand, category, competitor, and product-specific intent in separate intent themes when they require distinct promises or landing pages.

## 2. Current Google Ads layers (*to confirm* in docs and account)

| Concept | Google documented label | Audit check |
| --- | --- | --- |
| Search automation layer | AI Max for Search campaigns | Optimization layer on Search (not a separate campaign type) combining search term matching and asset optimization |
| Automated ad text | Text customization | Google's label replacing automatically created assets inside AI Max |
| Landing page matching | Final URL expansion | Check URL inclusions and URL exclusions plus destination parity before enabling |
| AI Max controls | Locations of interest, brand settings, URL controls | Verify account defaults and traffic leakage |
| Cross-inventory automated campaign | Performance Max | Automated inventory toward configured conversion goals |
| PMax channel breakdown | Channel performance report | Verify date-range availability and channel mix in account |
| PMax query control | Performance Max campaign and account negatives | Google documents Search/Shopping inventory negatives separately from brand exclusions |

## 3. AI Max for Search 2026 Operational Rules (*to confirm* in account)

| Control / rule | 2026 documented behavior | Operational check |
| --- | --- | --- |
| **Opt-in trio & lift benchmarks** | Combines Search term matching + Text customization + Final URL expansion. Google reports that advertisers who activate AI Max typically see **14% more conversions or conversion value at a similar CPA/ROAS**, and **27%** for campaigns still mostly on exact and phrase keywords (Google internal data, 2025; first-party: https://blog.google/products/ads-commerce/google-ai-max-for-search-campaigns/, checked 2026-12-08). These are Google's aggregates, not a forecast for this account: prove the lift with an experiment. No separate figure for Text customization plus Final URL expansion is confirmed (*to confirm*). | Requires conversion-based Smart Bidding (no minimum conversion volume threshold), but AI Max is expansionary: keep budgets **uncapped** and control spend via tCPA/tROAS targets so the campaign has headroom for incremental queries. |
| **Final URL Expansion dependency** | Both Text customization and Final URL expansion default **ON** when opting into AI Max. **Final URL expansion depends on Text customization**: turning off Text customization automatically turns off Final URL expansion, while Final URL expansion can be disabled independently. | Audit URL inclusions/exclusions and landing page parity before leaving Final URL expansion active; inspect full title + URL metrics in Final URL Expansion reporting. |
| **Text Guidelines (up to 40)** | Available in Search and PMax. Default guardrails prevent fabricating price or availability; add **up to 40 custom guidelines per campaign** covering **term exclusions** (negative keywords for ad copy) and **matching restrictions** (natural-language rules for what not to include). | Google checks every generated asset against all active guidelines. Populate brand/legal restrictions before enabling Text customization. |
| **Text Disclaimers** | Campaign-level disclaimers (Search rolling out; Demand Gen pilot for healthcare/sensitive verticals) are **guaranteed to serve in Description Line 1** even when Final URL expansion and Text customization are ON. | **Pinning override rule:** A text disclaimer **overrides any pinned Description Line 1**; a pinned description only serves if the disclaimer is paused or disapproved. |
| **Ad group-level Location of Interest** | Structured geo intent that replaces brittle location-stuffed keyword lists and fixes geo-mismatch when Final URL expansion routes wrong-city queries to a city-specific page. | Query-stated location is prioritized first; if none is stated (e.g., *"near me"*), searcher physical location is used. Trade-off: higher matching accuracy, lower traffic volume. |
| **DSA in-place migration (before Feb 2027)** | Auto-migration of Dynamic Search Ads (DSA) to AI Max shifted to **February 2027**. Use manual upgrade tools (`Dynamic Search Ads settings > Other settings` at campaign level) rather than waiting. | **Migrate in place before restructuring:** preserves ad group IDs and historical data (avoiding cold-start learning), carries unsupported criteria (categories, page contains) as read-only functional rules (pause/delete only), and maps DSA ad groups to RSAs. |
| **AI Overviews / AI Mode eligibility** | Ads in AI Overviews and AI Mode match to both the query and the AI response. Only broad match, AI Max keywordless matching, PMax, and DSA are eligible (not exact match). | **Updated rule:** Having the same keyword in exact match in the same ad group **no longer blocks the broad match keyword from triggering in AI Overviews**, because exact match is ineligible and does not compete. |
| **AI Max Experiments exclusion** | Current Google Ads Help excludes campaigns with **Text customization enabled** from the standard AI Max experiments setup flow (verified 2026-11-12). | Confirm current experiment eligibility in the account UI before scheduling an AI Max split test. |

## 4. Performance Max Inspect Checklist & 2026 Reporting / Routing

Before recommending PMax restructuring:
1. Audit conversion-goal and value integrity first (exclude low-intent micro-goals from Primary bidding).
2. Check Shopping-only (feed-only) vs asset-supported scope, listing groups, asset groups, search themes, audience signals, Final URL expansion, text customization, and brand exclusions.
3. Inspect overlap with Standard Search or Standard Shopping and verify product GTIN/brand/MPN and Merchant Center health (`>= 500 x 500` px minimum image check and feed accuracy *to confirm*).
4. Never infer hidden channel splits or query coverage not shown in reporting, and never split asset groups without a distinct product, message, destination, market, or margin hypothesis.

### PMax 2026 routing, reporting & creative refresh rules

- **PMax vs. Standard Shopping (and PMax vs. AI Max) arbitration:** PMax no longer automatically trumps Standard Shopping for identical SKUs; **highest Ad Rank wins** (same rule when PMax and AI Max both run Final URL expansion on a conversational query). Evaluate total performance at the **account level** as spend shifts. For deterministic routing, **eliminate SKU overlap** (assign SKUs to one campaign type) or **steer traffic via tROAS / tCPA targets** (more aggressive target wins more auctions).
- **Asset-level conversion metrics:** Evaluate individual text, image, and video assets on **conversions, conversion value, CPA, and ROAS**, not impressions, clicks, or asset labels alone.
- **Search Themes Usefulness Indicator + `Source` column (50-theme cap):** Up to **50 search themes per asset group**. Audit the **Usefulness Indicator** (*Useful* vs. *Limited/Not Useful*) together with the Search Terms Insights **`Source`** column to prune themes that merely duplicate keywordless AI coverage.
- **Channel Performance Report date scope:** Documented availability covers date ranges **after June 6, 2025** (applies to PMax and Demand Gen across Search, Search Partners, YouTube, Display, Discover, Gmail, and Maps).
- **Creative refresh only on measured decline (never fixed calendar):** Never swap assets on a blanket calendar schedule (e.g., every X weeks). Check asset reporting for a **marked decline relative to when the asset was fresh**. Keep strong-serving assets live and layer new assets in; only remove/replace when hitting ad capacity AND the asset shows significant decline.

## 5. Responsive Search ads and Dynamic Keyword Insertion (*to confirm*)

- **Documented input limits:** 3–15 headlines (30 chars max each), 2–4 descriptions (90 chars max each), 15 chars per display path (*to confirm* against current Google RSA docs; fill quality assets rather than padding weak variations).
- **RSA asset evaluation & Ad Strength:** Ad Strength uses cosine similarity to diagnose headline/description uniqueness and format coverage (headroom diagnostic, not a direct performance score). Keep low-impression assets that still convert (valuable niche combinations); replace assets with low/no impressions and zero conversions after a few weeks with distinct variations.
- **Combination integrity:** Google warns assets can reorder or omit optional lines in previews and live formats. Write lines that stay accurate independently without relying on another headline to add a material qualifier, price condition, or eligibility rule. Verify pinning only where mandatory legal or commercial disclaimers require fixed placement (note Text Disclaimers override pinned Description Line 1).
- **Keyword Insertion (`{KeyWord:...}`):** Inserts eligible ad-group keywords (not raw user search terms). Check every single eligible keyword and fallback against grammar, length limits, brand/competitor trademark policy, and offer truthfulness before proposing insertion.
- Route finished ad copy rewriting to `10-ad-copy` and landing page changes to `12-landing-page` or `13-*`.

## Sources (Official @GoogleAds & Google Ads Help, 2026)

- *Is your Search campaign structure holding back performance?* (`@GoogleAds`, 2026-02-11): https://www.youtube.com/watch?v=vIf0EiCQtZI
- *How to build a retail growth engine in 2026* (`@GoogleAds`, 2026-04-08): https://www.youtube.com/watch?v=oZVTJEwjtQU
- *On-brand, at scale: Driving performance with AI creative* (`@GoogleAds`, 2026-05-06): https://www.youtube.com/watch?v=l-apt4Yb0aw
- *Paid Search Association AMA: AI Max Q&A* (`@GoogleAds`, 2026-07-15): https://www.youtube.com/watch?v=Kgol6h7fREk
- *Demand Gen campaign creative, explained: asset variety, testing, and fatigue* (`@GoogleAds`, 2026-10-01): https://www.youtube.com/watch?v=yz-ui2LSMtQ
- Google Ads Help documentation (AI Max Text customization / Final URL expansion dependency & Experiments exclusion, PMax asset-level conversion metrics, Search Themes Usefulness Indicator & `Source` column, Channel Performance Report post-2025-06-06 date scope; audited 2026).
