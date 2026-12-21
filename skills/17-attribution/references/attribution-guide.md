# Attribution guide

## Views

| View | Bias |
| --- | --- |
| Platform-reported | Over-credits itself; view-through; its own windows |
| Last click (store or analytics) | Under-credits channels that start demand; untagged traffic lands in direct or none |
| Data-driven (in a tool) | Only sees touches it tracks |
| Self-reported survey | Recall bias; low response; good for podcasts and word of mouth |
| MMM | Needs long history and variation; slow; aggregate |
| Incrementality test | Strongest for one question; costs time and spend |

## Reconcile

Sum each view's credit for the period and compare with total orders from the system of record. Views that claim more than total orders are double counting or have a defect.

## MMM fit

Needs many weekly periods, multiple channels with real spend changes, and few confounders (cite a chosen framework's official docs with URL and access date if stating exact minimum-history rules; otherwise judge from the months present and mark *(assumption)*).

## Decisions

Routine: the decision view with its bias. Big moves (doubling, cutting a channel): an incrementality test.

## Platform-comparable views (Demand Gen vs. paid social)

- **Platform-Comparable Conversions (`checked 2026-12-06`; verify Google Ads UI availability):** Google's Data-Driven Attribution splits cross-Google credit (for example, between Demand Gen and Search), which can make Demand Gen CPA appear higher than siloed social platforms claiming full credit plus view-throughs. Platform-Comparable Conversions isolates Demand Gen from other Google campaigns and includes view-through conversions for directional apples-to-apples comparison against paid social.
- **Mandatory guardrails:** Never sum Platform-Comparable Conversions with Search or PMax conversions (causes double counting across Google), and grade the metric strictly as `C0` platform-reported directional data, never causal incrementality (`17-incrementality`).

## Meta attribution settings and counting rules

- **Incremental Attribution (optimization setting):** Shifts ad-set delivery toward incremental conversions rather than high-probability organic or returning buyers (first-party: https://developers.facebook.com/docs/marketing-api/reference/ads-action-stats/, checked 2026-12-06). Expect retargeting contraction and lower Ads Manager reported conversions and ROAS; evaluate against backend store or CRM revenue rather than platform ROAS alone, and verify current ad-set eligibility before switching.
- **1-day engaged-view (`engaged_view`):** Credits a conversion within 1 day after watching 10s+ of a skippable video ad (or all of a shorter video) without clicking (first-party: https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/, checked 2026-12-06). Keep it separate from 7-day click and 1-day view-through, and never sum across channels.
- **First conversion vs. All conversions:** **All conversions** (default) counts every qualifying event per user in the window; **First conversion** counts only the first instance per user (first-party: https://developers.facebook.com/blog/post/2025/10/16/ads-insights-api-metric-availability-updates/, checked 2026-12-06). Compare both when repeat purchases or multi-step leads inflate acquisition efficiency.

## Sources

- Accelerate with Google / `@GoogleAds` (2026-10-12, checked 2026-12-06), *YouTube Foundation: Convert Demand with AI-Powered Demand Gen*: https://business.google.com/en-all/accelerate/resources/articles/discover-how-to-unlock-new-growth-channels-and-convert-high-intent-consumers/ and https://www.youtube.com/watch?v=qJFkeHD-11s
- Meta Developers attribution and Insights API updates cited inline above (checked 2026-12-06).
