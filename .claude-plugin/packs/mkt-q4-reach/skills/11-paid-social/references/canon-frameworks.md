# Canon Frameworks: `11-paid-social`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Attention-Adjusted Media and Active Attention Threshold (aCPM / 2.5s Heuristic)

- **Source:** Karen Nelson-Field, *The Attention Economy and How Media Works*
- **Core rule / steps / formula:**

Evaluate platforms, placements, and formats on Active Attention Seconds (eyes on ad) rather than raw viewable impressions, using attention as a directional creative and placement diagnostic alongside cost per business outcome (never as a substitute for the business outcome):
1. Where attention data is available, compute `aCPM = CPM / (Active Attention Seconds per Impression)` to compare cost per attentive second across placements.
2. Use Nelson-Field's published ~2.5-second active-attention memory-encoding floor as a directional research heuristic (not an account benchmark) when assessing whether a format holds attention long enough to register brand and message.
3. Scrutinize cheap-CPM scroll-past placements with minimal active attention against actual business-outcome lift before shifting budget into them.

- **When to use:** Comparing media efficiency across Meta Feed, Reels, TikTok, YouTube, display, and CTV, and diagnosing why cheap-CPM placements fail to produce business outcomes.
- **Failure mode:** Optimizing media buying for lowest raw CPM or viewability, shifting spend into scroll-past banner or feed placements that generate cheap impressions without incremental business outcomes.

## 2. Meta Attribution-Window and Breakdown-Effect Diagnostic

- **Source:** Jon Loomer (verify current Meta attribution settings and breakdown-effect documentation in official Meta Business Help before stating platform behavior as current)
- **Core rule / steps / formula:**

Audit Meta Ads performance with two mandatory checks before making budget or targeting cuts:
1. **Attribution-Window Split:** Compare click-through vs view-through attribution columns in Ads Manager (for example, `7-day click` vs `1-day view`, confirming which windows are currently available in the account). When a large share of reported purchases on retargeting or broad Advantage+ campaigns comes from view-through credit (rather than click-through), Meta may be claiming organic, email, or repeat-buyer sales; reconcile against store or CRM data and verify incrementality via holdout rather than treating platform view-through ROAS as incremental profit.
2. **Breakdown Effect Rule:** Never pause a seemingly higher-CPA placement, age, or gender segment in a breakdown table from average CPA alone without checking marginal volume and blended cost per business outcome, because Meta's documented breakdown effect shows that auction delivery shifts spend dynamically across segments over time.

- **When to use:** Auditing Meta Ads ROAS inflation, reconciling Meta Ads Manager against Shopify or CRM revenue, or evaluating placement and demographic breakdowns.
- **Failure mode:** Turning off 'expensive' placements (such as Reels or Audience Network) based on misread breakdown averages, or scaling a retargeting campaign whose reported ROAS is driven predominantly by view-through credit on existing buyers.
