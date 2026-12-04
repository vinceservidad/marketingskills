# Google Ads AI Power Pack, Value-Based Bidding & Experiments Playbook

Distilled from official `@GoogleAds` playbooks (Google Marketing Live 2025/2026, *Ads Decoded*, *Value-based bidding for lead gen*, and *Budget & Bidding Controls*) and Google Ads Help documentation. Platform mechanics, eligibility thresholds, and UI names evolve; verify current Google Ads Help documentation (cite URL and access date) or mark *to confirm* before treating any capability as live in an account.

## 1. The AI Power Pack: How Google's 3 AI Campaign Types Work Together

Rather than forcing one campaign type to do every job, separate campaign roles cleanly by buyer intent and funnel stage:

| Campaign type | Primary job | Key guardrails & controls |
| --- | --- | --- |
| **Demand Gen** | Create visual demand at top/mid funnel (YouTube In-Stream, Shorts, Discover, Gmail) | Configure **Ad-Group Channel Controls** (All Google vs. Owned & Operated only to omit third-party Display vs. granular isolation such as YouTube Shorts-only for 9:16 vertical creative). Require creative variety (`09-ad-creative`). |
| **AI Max for Search** | Expand Search intent capture into complex, multi-word and conversational queries (successor to legacy DSA) | Enable only on Search campaigns backed by clean conversion signals (never low-quality click/form-fill spam). Retain Search guardrails: negative keywords, brand exclusions/inclusions, URL exclusions and search-term intent review. |
| **Performance Max (PMax)** | Capture cross-channel conversions across Search, Shopping, YouTube, Discover, Gmail and Maps | Audit spend and conversion splits via **Channel Performance Reporting** (verify availability in the account), apply brand exclusions and campaign-level negatives, and pair with clean feeds (`11-shopping-feeds`) for e-commerce. |

## 2. Value-Based Bidding (VBB) for Lead Gen & AI-Qualified Calls

Bidding on raw form fills or raw phone clicks teaches Smart Bidding to buy the cheapest people who submit forms: often spam, students, or unqualified buyers.

- **Map the real lead-to-revenue funnel:** Identify every stage in the CRM (e.g., Raw Lead -> Marketing Qualified -> Sales Qualified / Booked Call -> Closed Won) with observed stage-to-close conversion rates and average deal value from the business's own CRM (never invented industry averages).
- **Assign proxy stage values cleanly:**
  - `Stage Value = Observed Close Rate from that Stage x Average Customer Value (or Contribution Margin)`.
  - If CRM volume for Closed Won is too sparse for weekly bidding feedback, optimize on the **closest reliable qualified stage** (e.g., SQL / Qualified Call) while still importing Closed Won for reconciliation.
- **Feedback speed matters:** Import offline conversions on a consistent, frequent cadence via **Google Ads Data Manager** or Enhanced Conversions for Leads (`17-tracking-plan`) so Smart Bidding sees qualified outcomes within the conversion window.
- **AI-Qualified Call Leads:** When phone calls are a primary conversion path, separate raw call clicks from genuinely qualified calls (duration thresholds or Google Ads AI-qualified call conversion tracking; verify current eligibility/region support in official docs) before bidding on calls.

### VBB Expansion Levers (2026)

| Lever | Purpose & mechanics | Guardrails & inputs |
| --- | --- | --- |
| **Conversion Value Rules** | Apply auction-time value multipliers or adjustments by geographic location, device, or audience segment without modifying base conversion tags. | Verify rule precedence and avoid stacking adjustments that distort actual margin. |
| **Customer Lifecycle Goals: New Customer Acquisition (NCA)** | 3 bidding modes plus 1 observation mode: (1) **New Customer Value mode** (bid higher based on LTV), (2) **New Customer Only mode** (dedicated budget), (3) **High-Value New Customer mode** (bid higher for prospects matching top-LTV Customer Match lists), and (4) **Reporting Only mode** (observe NCA split before bidding). | Detection relies on 3 inputs: refreshed Customer Match lists, 540-day conversion auto-detection, and the `new_customer` conversion tag parameter (plus conversion tracking / OCI). |
| **Customer Lifecycle Goals: Retention** | **Win-back mode** (bid higher for lapsed customers in PMax/Search), **Re-engagement Only mode** (dedicated PMax budget for churned/disengaged lists, expanding to Search/Shopping), and **Loyalty mode** (GA in PMax/Shopping: differential bidding plus loyalty promotional pricing on PLAs). | Requires refreshed first-party audience lists via Data Manager; verify current campaign eligibility in account. |
| **Profit / Margin Bidding** | Pass gross profit margin (or COGS-adjusted value) directly in the tag or via Offline Conversion Import (OCI) / Enhanced Conversions for Leads so Smart Bidding prioritizes contribution profit over high-price, low-margin items. | Never pass noisy, placeholder, or misaligned values; if value signals are weak, stay on Max Conversions / tCPA until value data is accurate. |

## 3. Smart Bidding 2026 Rules, Budget Pacing & Learning Hygiene

- **Cold-start bidding rule:** Do not start on Max Clicks or Manual CPC just to gather data. Start directly on Max Conversions / tCPA or Max Conversion Value / tROAS; Smart Bidding trains across conversions in the entire account, not only an isolated campaign. Set a target when you know your business goal.
- **Data density threshold (~15 conv/30d):** General target is ~15 conversions per 30-day period. Pool low-volume campaigns that share identical goals and targets using **portfolio bid strategies** and **shared budgets** (so one campaign is not budget-capped while a sibling has surplus). If volume remains below threshold, bid to a reliable upper-funnel conversion signal.
- **Post-August 17, 2026 budget-capped exact-target enforcement:** Smart Bidding now aims to hit the exact set tCPA or tROAS target regardless of budget constraints. Uncapped campaigns see no spend impact, but budget-limited campaigns that previously over-achieved their target will adjust into different auctions to converge on the set target.
  - *Required audit:* Check all budget-limited campaigns for gaps between set target and actual achieved CPA/ROAS over a full conversion cycle in the Bid Strategy Report. To keep current volume at current efficiency, set the target to the historical average.
- **Learning period & target-edit hygiene:** Changing a target or daily budget on an existing steady-state campaign does **not** reset a learning period (backend systems scale bids proportionally using existing bid landscapes). Learning periods apply to net-new campaigns (launch new holiday campaigns a few days early to reach steady state). Wait at least one full conversion cycle between target adjustments and exclude the conversion delay window (or use UI predicted conversions/value) when evaluating. If a campaign is *Limited by target* (tCPA too low or tROAS too high), relax targets within profitability guardrails.
- **Smart Bidding Exploration:** Available on tROAS Search campaigns and expanding to PMax for Retail (with product feeds) and Shopping campaigns. Gives the model a surgical ROAS flexibility tolerance (via UI slider) to explore new queries while protecting core efficiency, delivering **+10% more conversions on average** compared to lowering the tROAS target across the board. Requires uncapped demand-led budgets and pairs with AI Max. Track results via total conversions and the **Traffic Diversity** metric (unique search terms with impressions, clicks, or conversions).
- **Journey-Aware Bidding vs. Lead Intent Scoring:**
  - **Journey-Aware Bidding (Search tCPA beta):** Backend AI upgrade requiring no manual toggle. Qualifying condition: measure upper-funnel form fills (do not bid to them) while bidding to sparse lower-funnel imported leads (SQL / converted lead). Supplies earlier reactivity across long sales cycles (e.g., 7 to 14 days).
  - **Lead Intent Scoring (pilot):** Scores incoming Google Ads leads as High / Medium / Low intent in the CRM for **sales follow-up prioritization only, not for bidding**.
- **Primary vs. Secondary conversion actions:** Secondary actions report in `All conversions` and are ignored by bidding unless explicitly included in a custom goal assigned to the campaign.
- **Daily vs. monthly spending limits:** Under standard daily budget pacing, a campaign may spend up to 2x its average daily budget on high-demand days while staying capped at `average daily budget x 30.4` over a billing month (verify current Google Ads Help billing-limit documentation). **Campaign Total Budgets** apply to fixed-duration launches on net-new campaigns only (cannot toggle daily/total on existing campaigns) and can underspend if limited by target. Use **Seasonality Adjustments** only for short, sudden conversion-rate spikes (e.g., a 3-day flash sale), not recurring major holidays.
- **Avoid starving Smart Bidding & destination hygiene:** Setting a daily budget far below realistic cost per business outcome prevents sufficient signal collection; hand scale-up decisions to `19-scale-paid`. Before raising spend or debugging sudden drops, check for *"Destination not working"* or serving disapprovals (HTTP errors, geo-blocks, slow mobile timeouts).

## 4. Demand Gen & Cross-Campaign Spend Levers (2026)

| Lever | 2026 operational rule | Guardrail / benchmark |
| --- | --- | --- |
| **Daily budget & budget-per-asset discipline** | Bare minimum Demand Gen daily budget best practice is **$100/day**. Prioritize asset quality over extreme quantity. | Flooding a small daily budget with many non-feed images/videos prevents the system from exploring them; higher budget per asset yields faster creative test conclusions (retail feeds run on feed-scale systems). |
| **Lookalike Segments & Suggestion Mode** | Built from first-party seed lists with 3 reach tiers: **Narrow (2.5%)**, **Balanced (5%)**, and **Broad (10%)**. | Default **Suggestion Mode** treats Lookalikes as directional signals (labeled *signal* in Audience Reporting) so AI can capture high-propensity buyers outside the strict boundary based on real-time context, unless explicitly locked as a hard targeting constraint. |
| **Product Feeds in Demand Gen** | Link a Merchant Center product feed to turn YouTube, Shorts, Gmail, Discover, and CTV ads into shoppable storefronts. | Drives **+33% average conversion lift** (Demand Gen conversions per dollar grew 26%+ YoY). **Shoppable CTV** auto-generates scannable **QR codes** from the GMC product link or final URL with zero extra setup. |
| **Channel Prioritization & Budget Allocation** | Account- or campaign-level controls (compatible with shared budgets). All channels default to high priority; mark specific channels (e.g., Search Partner Network, GDN vs. Google O&O) as **low priority** so high-priority channels fund first at target. | **Budget Allocation** adds a percentage daily cap (e.g., 10%) on low-priority channels even in uncapped campaigns. Legacy hidden GDN prioritization on Search retires around Feb-March 2027 (use *"match my current settings"* or set GDN to low priority plus a cap). |
| **Promotion Mode (Search & PMax)** | Schedules promotional start/end dates, budget/target shifts, faster ramp-up, and activates Smart Bidding Exploration during the promo window. | Works on existing steady-state campaigns or paired with Campaign Total Budgets on new campaigns. |

## 5. Proving Changes with Google Ads Experiments (A/B Testing)

Never judge a major bidding, match-type, AI Max, or landing-page change from simple before-vs-after date comparisons (seasonality, competition, and demand shift week to week).
- Use native **Google Ads Experiments** (cookie-based or search-based 50/50 clean split) to test **one variable at a time** (e.g., Broad Match + Smart Bidding vs. existing match types, AI Max on vs. off, tCPA vs. VBB/tROAS).
- Define the business outcome, minimum duration/sample (accounting for conversion lag), and decision rule up front (`18-ab-testing`), and require owner approval before applying any winning experiment arm.

## Sources (Official @GoogleAds & Google Ads Help, 2026)

- *Is your Search campaign structure holding back performance?* (`@GoogleAds`, 2026-02-11): https://www.youtube.com/watch?v=vIf0EiCQtZI
- *Budgets, bidding & AI-powered campaigns: Best practices for 2026* (`@GoogleAds`, 2026-03-11): https://www.youtube.com/watch?v=rI5ZmVloHo8
- *How to build a retail growth engine in 2026* (`@GoogleAds`, 2026-04-08): https://www.youtube.com/watch?v=oZVTJEwjtQU
- *Google Marketing Live 2026 in under 15 minutes* (`@GoogleAds`, 2026-05-21): https://www.youtube.com/watch?v=HjMHj0uLI1k
- *Community Q&A: August 17 bidding update* (`@GoogleAds`, 2026-08-05): https://www.youtube.com/watch?v=tqp-pQkKLT4
- *How to drive better Google Ads lead gen with first-party data* (`@GoogleAds`, 2026-09-17): https://www.youtube.com/watch?v=lJJBKu8zyAs
- *Demand Gen campaign creative, explained: asset variety, testing, and fatigue* (`@GoogleAds`, 2026-10-01): https://www.youtube.com/watch?v=yz-ui2LSMtQ
- *How to guide campaign spend with Google Ads budget and bidding controls* (`@GoogleAds`, 2026-10-15): https://www.youtube.com/watch?v=HaoMqRGlmp8
- Google Ads Help documentation (Conversion Value Rules, Customer Lifecycle Goals / NCA modes, Demand Gen Lookalike Segments & Suggestion Mode; audited 2026).
