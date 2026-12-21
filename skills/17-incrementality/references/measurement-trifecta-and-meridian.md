# The Modern Measurement Trifecta & Meridian MMM Guide

Distilled from official `@GoogleAds` measurement playbooks (*Attribution, incrementality & MMM: The modern measurement trifecta* and *One year testing Meridian*). Platform experiment thresholds and Meridian features change; verify current official Google Ads Help and Meridian documentation (cite URL + date) or mark *to confirm*.

## 1. Why One Measurement Method Is Never Enough (The Trifecta)

Every measurement method answers a different question and has a distinct blind spot. Combine all three rather than asking one tool to do all three jobs:

| Pillar | Question it answers | Cadence & granularity | Blind spot |
| --- | --- | --- | --- |
| **Attribution** (`17-attribution`) | Which campaigns, ads and keywords should get daily bid/creative adjustments? | Daily / weekly; campaign & ad level | Over-credits lower-funnel/brand/retargeting touches; misses offline & non-clickable media. |
| **Incrementality / Lift Experiments** (`17-incrementality`) | Did this channel or campaign actually cause net-new revenue/customers that would not have happened anyway? | Periodic tests (weeks); channel / geo / campaign level | Point-in-time snapshot; tests one lever at a time; needs clean holdout or geo controls. |
| **Marketing Mix Modeling (MMM, e.g., Meridian)** | How should next quarter's total budget split across all channels (paid, brand, offline, seasonal) for maximum marginal ROI? | Quarterly / annual; channel & macro level | Needs sufficient historical time-series data; uncalibrated MMMs can misestimate digital causality. |

## 2. Lower-Threshold Incrementality Testing

Historically, formal platform lift studies required very large budgets, locking small and mid-sized advertisers out of causal proof.
- Modern geo-based and platform-native incrementality experiments (including Google Ads' lowered-threshold incrementality tests; verify current minimum spend requirements and eligibility in official Google Ads Help docs) make causal testing feasible for mid-sized accounts.
- Still check statistical power FIRST against the business's own baseline sales variance by region: a smaller budget threshold does not override basic math if baseline volume is too noisy to detect the minimum profitable lift.

## 3. Calibrating MMM with Incrementality Priors (Meridian)

Google's open-source Bayesian MMM framework (**Meridian**, with **Meridian GeoX** geo-experiment design, **Meridian Studio** on GCP/BigQuery, and turnkey **Meridian in Google Analytics 360** + Scenario Planner; *to confirm* current availability) solves the classic MMM vs. attribution split by **calibrating the model with incrementality results**:
- Run a clean geo-lift or holdout experiment on a core channel first (`17-incrementality`), measuring net-new orders/revenue in the store or CRM.
- Feed the measured incremental ROI and its uncertainty interval into the MMM as a **Bayesian prior** so the model anchors channel elasticity to real causal evidence rather than pure historical correlation.
- Use scenario planning to inspect diminishing-returns saturation curves before shifting quarterly budgets (`19-scale-paid`, `20-budget`).
- **Stakeholder framing:** Position MMM as a directional, probabilistic testing compass that speaks in topline revenue, profit, and diminishing returns and compounds in accuracy over 12 months as lift tests calibrate priors, not a day-one "exact true ROI" oracle.

### Meridian MMM operational readiness thresholds & validation

Do not recommend building an MMM for an early-stage business that fails these gates; start with clean source-of-truth tracking (`17-tracking-plan`), unit economics (`17-unit-economics`), and focused holdout/geo tests first.

| Readiness gate | Operational threshold (2026 field guidance) | Failure mode to prevent |
| --- | --- | --- |
| **Spend & channel variance** | Viable down to **~$20k-$30k/month per platform** with meaningful spend variance across **4+ channels or campaign types** (e.g., PMax vs. Standard Shopping, brand vs. non-brand, prospecting vs. remarketing). | **Flat spend fails at any budget:** High spend with unchanging allocation yields unusable MMM signals; variance matters more than raw spend. |
| **Geo granularity & aggregation** | Pull **daily geo-level data** (typically US state or DMA) for all media channels plus revenue/leads into a warehouse, then **aggregate weekly** for Meridian inputs. | National-only totals discard regional variance needed to separate media impact from macro trends. |
| **History window** | **2 to 4 years** of clean weekly history (3-4 years ideal; 2 years minimum for seasonality; 18 months observed only as an absolute floor after a major business-model shift). | Less than 2 years cannot separate seasonal peaks from ad elasticity. |
| **External control variables** | Interview leadership, sales, and finance to include non-marketing drivers (e.g., commodity/input prices, local weather, major promotions/Black Friday). | Omitting major non-media demand drivers attributes their revenue swings to paid media. |
| **Validation & trailing-week rule** | Validate with **Holdout MAPE** (e.g., holding out the last 8 weeks against actuals) targeting **<15%**. **Exclude partial trailing weeks** from inputs. | Running the model mid-week with an incomplete current week corrupts Holdout MAPE (predicting 7 days against 2-3 days of actuals). |

## 4. Meta Robyn MMM and choosing Robyn vs. Google Meridian

**Robyn** is Meta Marketing Science's open-source MMM combining **Prophet** (trend/seasonality/holidays), **Ridge regression** (correlated channels), **Nevergrad** multi-objective evolutionary hyperparameter tuning, **Conversion Lift** calibration, and a marginal-ROI **budget allocator** (first-party: https://github.com/facebookexperimental/robyn, checked 2026-12-06) (first-party: https://facebookexperimental.github.io/Robyn/, checked 2026-12-06).

| Factor | Meta Robyn | Google Meridian |
| --- | --- | --- |
| **Method** | Frequentist Ridge + Prophet + Nevergrad Pareto candidates. | Full Bayesian hierarchical MMM with posterior uncertainty intervals. |
| **Calibration** | Selects/calibrates candidates against Conversion Lift or geo tests. | Uses geo-lift or holdout results directly as Bayesian ROI priors. |
| **Data & stack** | Fits R-based (or Python-port) teams with national/regional series and Meta lift history. | Fits Python / GCP / BigQuery teams with geo-level (state/DMA) data and GeoX / GA360. |
| **Readiness** | Same history, spend-variance, and holdout-validation gates; skip MMM on short or flat-spend data. | Same readiness gates; start with clean tracking and holdout/geo tests first. |

## Sources

- Google Ads Help & Meridian documentation (verify current eligibility, GA360 availability, and lift-study thresholds with URL and date).
- `@GoogleAds` (2026-05-21), *Google Marketing Live 2026 in under 15 minutes*: `https://www.youtube.com/watch?v=HjMHj0uLI1k`
- `@GoogleAds` (2026-09-02), *Attribution, incrementality & MMM: The modern measurement trifecta*: `https://www.youtube.com/watch?v=33cFdnC6k9A`
- `@GoogleAds` (2026-09-02), *One year testing Meridian: Real agency results and takeaways*: `https://www.youtube.com/watch?v=fMaPvjp1eEs`
- Meta Marketing Science Robyn MMM docs cited inline above (checked 2026-12-06).
