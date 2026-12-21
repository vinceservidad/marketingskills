# Causal Evidence Ladder (C0 to C5) and Lift Study Selection

Use when grading marketing claims, choosing an incrementality test design, or deciding whether reported results are strong enough to justify a budget jump or channel exit. Causal evidence complements `17-attribution` and Meridian MMM (`references/measurement-trifecta-and-meridian.md`).

## 1. The Causal Evidence Ladder (C0 to C5)

Classify every performance claim honestly by its weakest structural link:

| Level | Underlying evidence | What decision it supports |
| --- | --- | --- |
| C0 | Platform-attributed conversions or ROAS (no control) | Delivery and creative triage only; never proof of incremental lift regardless of sample size |
| C1 | Multi-source correlation or uncontrolled before-and-after | Hypotheses and test prioritization |
| C2 | Modeled attribution or uncalibrated MMM with explicit assumptions | Directional planning, revisable as real tests run |
| C3 | Quasi-experiment (matched geo markets, synthetic control, interrupted time series) | Provisional causal estimate inside the tested scope |
| C4 | Randomized controlled experiment (user holdout, randomized geo-lift, switchback, validated platform lift) | Causal estimate inside the tested population, offer, and window |
| C5 | Replicated randomized experiments across periods, geographies, or channels | Standing strategic rule within established boundaries |

Match the required evidence level to the cost of being wrong: reversible low-spend tests only need `C1-C2`, whereas sustained scaling steps or cutting a core channel warrant `C3` minimum and `C4` preferred (`19-scale-paid`).

## 2. Lift study selector (User Holdout vs. Geo-Lift vs. Platform Lift)

| Method | Best fit | Primary watch-outs |
| --- | --- | --- |
| Geo-lift experiment | Channel-level incrementality (Meta, YouTube, Search, multi-channel) | Avoid choosing "best" and "worst" cities after launch; balance pre-test regional variance and run long enough for power |
| User holdout / PSA | High-volume single-platform accounts with native holdout support | Guard against cookie loss, cross-device leakage, and spillover between household/account users |
| Platform lift studies (Meta Conversion Lift / Brand Lift, Google Lift) | Validated ad-account lift when eligible (*to confirm* current minimums/tools) | Apply seller-grades-own-work scrutiny: reconcile conversions in the store/CRM rather than platform events alone, verify unexposed control integrity |

**Google Lift study operational prerequisites (`checked 2026-12-06`; verify current Help and account eligibility):**
- **User-based Conversion Lift:** Serves the live ad to an exposed group and a **ghost ad** to a randomized control group (`C4` within platform scope; still reconcile conversions against store/CRM). Currently requires **account-manager whitelisting and setup** (verify current self-serve vs. rep-managed eligibility).
- **Brand Lift (5 survey question types):** Confirm before launch both (a) survey-question alignment with the campaign objective (e.g., ad recall/awareness for product launches vs. favorability/consideration for ambassadors) and (b) that the video creative actually communicates what the survey asks.

## 3. Meta Blueprint lift-study guardrails (distilled from 2026 guides)

- Compare the **assigned opportunity-to-see (test)** population against the **assigned unexposed (control)** population, never comparing only users who clicked or viewed against everyone else (selection bias invalidates lift).
- Hold creative, bidding, and major budget changes steady mid-test, wait out post-exposure purchase lag, and compute incremental CAC as `test spend / net incremental customers` in the system of record.
- Never scale a `C4` result automatically into a different season, higher CPM tier, or new offer without confirming unit economics (`17-unit-economics`) and operational capacity (`19-scale-paid`).

## 4. Google Ads Templated Experiments playbook

Use Google Ads native experiments for clean in-account causal testing (`C4` inside the tested campaign scope; reconcile against store/CRM outcomes whenever possible):

| Control / parameter | Official 2026 operational rule (*to confirm* current UI labels) |
| --- | --- |
| **Templated vs. Custom** | Always check **Templated Experiments** first (`Experiments > Campaign features`, e.g., AI Max for Search, Budget & Bidding Target tests). Templates isolate one variable with a **50/50 in-campaign traffic split** (no campaign copy/draft), reducing setup drift and learning periods. Use Custom Experiments only for multi-variable changes or when no template exists, and keep **Sync ON** (must be enabled at setup; cannot be added mid-test). |
| **Statistical engine** | Uses **jackknife (leave-one-out) resampling** with consistent user-level bucketing so high-value or repeat-converter outliers stay in one arm/bucket and do not cause false positives. |
| **Multi-campaign & shared budgets** | Pool **multiple campaigns, shared budgets, and portfolio bid strategies** in one experiment (each split 50/50) to capture inter-campaign cannibalization in aggregate and increase statistical power. For PMax or Demand Gen uplift, use **Comparable Campaigns** grouping (Control = existing account; Treatment = existing account + PMax/Demand Gen) to measure net incremental lift rather than credit shifted from Search. |
| **Runtime & conversion lag** | Run **4 to 6 weeks** (~1 week ramp + 4-5 weeks measurement), then **wait for conversion lag** to settle before reading final results. When testing Manual CPC vs. Smart Bidding, set trial tCPA/tROAS to the historical Manual CPC average excluding the conversion delay window. |
| **Confidence thresholds** | Toggleable in the report UI: use **80% confidence** (with marketer judgment) for directional single-campaign improvements and self-optimizing AI features; require **95% confidence** before rolling major structural changes out to untested campaigns account-wide. |

- **Debugging flat or failed tests (6 checks):** (1) verify conversion tracking optimizes for the deep business goal, (2) confirm 4-6 week duration, (3) confirm AI Max features (text customization / Final URL Expansion) were not disabled, (4) check treatment budget caps (a 50/50 traffic split does not mean 50/50 spend if treatment wins more efficient auctions), (5) audit Search Terms Report for negatives, and (6) pool multiple campaigns for power.
- **Post-experiment slump:** Applying a winning custom trial back to the base campaign can trigger a brief dip while the base campaign adapts to the winning traffic pattern; avoid knee-jerk reversions.
- **Demand Gen 3-stage evaluation cadence & Full-Funnel Impact Report (FFIR) (`checked 2026-12-06`; verify availability):** Avoid cutting Demand Gen prematurely: (1) hold changes through the initial learning phase; (2) during weeks 1 to 4, monitor short-term directional signals via **Attributed Branded Searches (ABS)** and **Platform-Comparable Conversions** (`C0/C1`, `17-attribution`); (3) at 4+ weeks (aligned to purchase cycle), evaluate side-by-side PMax/Search synergy across **net-new reach efficiency**, **mid-funnel demand creation** (ABS / Search Lift), and **assisted conversion synergy**, using the rep-requested **Full-Funnel Impact Report (FFIR)** (*managed-account availability; to confirm*) for full-funnel summary, **user reach overlap**, and **converted user overlap** alongside formal lift studies.

## Sources

- Meta Media Buying (Feb 2026) and Creative Strategy Professional (July 2026) study guides; Google Ads incrementality and Experiments documentation; The Complete Marketing System, section 17 Measurement (Servidad, 2026).
- `@GoogleAds` (2026-11-18), *A/B testing in Google Ads: How to prove what works*: `https://www.youtube.com/watch?v=1mTKp8qdEpA`
- Accelerate with Google / `@GoogleAds` (2026-10-12, checked 2026-12-06), *YouTube Foundation: Convert Demand with AI-Powered Demand Gen*: `https://business.google.com/en-all/accelerate/resources/articles/discover-how-to-unlock-new-growth-channels-and-convert-high-intent-consumers/` and `https://www.youtube.com/watch?v=qJFkeHD-11s`
