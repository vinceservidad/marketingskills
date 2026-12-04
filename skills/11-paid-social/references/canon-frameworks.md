# Canon Frameworks: `11-paid-social`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Attention-Adjusted Media and Active Attention Threshold (aCPM / 2.5s Rule)

- **Source:** Karen Nelson-Field, *The Attention Economy and How Media Works*
- **Core rule / steps / formula:**

Evaluate platforms, placements, and formats on Active Attention Seconds (eyes on ad) rather than raw viewable impressions:
1. Compute `aCPM = CPM / (Active Attention Seconds per Impression)` to compare true cost per attentive second across channels.
2. Treat ~2.5 seconds of active attention as the minimum memory-encoding floor.
3. Reject cheap placements with sub-1-second active attention even if raw CPM looks low.

- **When to use:** Comparing media efficiency across Meta Feed, Reels, TikTok, YouTube, display, and CTV, and auditing why cheap-CPM placements fail to lift sales.
- **Failure mode:** Optimizing media buying for lowest raw CPM or viewability, shifting spend into scroll-past banner or feed placements that generate zero memory lift.

## 2. Meta Attribution-Window and Breakdown-Effect Diagnostic

- **Source:** Jon Loomer
- **Core rule / steps / formula:**

Audit Meta Ads performance with two mandatory checks before making budget or targeting cuts:
1. **Attribution-Window Split:** Compare `7-day click` vs `1-day view` conversions. If >40% to 50% of reported purchases are 1-day view on retargeting or broad Advantage+, Meta is likely claiming organic, email, or repeat-buyer sales; adjust optimization or verify via holdout.
2. **Breakdown Effect Rule:** Never pause a seemingly higher-CPA placement, age, or gender segment in a breakdown table without checking marginal volume, because Meta's auction already allocates spend dynamically across segments to minimize blended CPA.

- **When to use:** Auditing Meta Ads ROAS inflation, reconciling Meta Ads Manager against Shopify or CRM revenue, or evaluating placement and demographic breakdowns.
- **Failure mode:** Turning off 'expensive' placements (such as Reels or Audience Network) based on misread breakdown averages, or scaling a retargeting campaign whose ROAS is 80% view-through credit on existing buyers.
