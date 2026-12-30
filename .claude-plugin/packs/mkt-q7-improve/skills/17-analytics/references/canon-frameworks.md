# Canon Frameworks: Analytics

Operational playbooks from marketing canon that complement [methods.md](methods.md) and [analytics-guide.md](analytics-guide.md).

## 1. Double Jeopardy and Duplication of Purchase Diagnostic

- **Source:** Andrew Ehrenberg (*Repeat-Buying*; Ehrenberg-Bass empirical laws)
- **Core rule / steps / formula:**
  1. **Double Jeopardy Check:** Plot brand penetration (% of category buyers) against purchase frequency or repeat rate across your brand and competitors. Smaller brands predictably have both fewer buyers and slightly lower loyalty/repeat rates than larger brands. Do not misdiagnose a normal Double Jeopardy gap as a retention crisis requiring a loyalty program; prioritize penetration growth unless your repeat rate falls materially below the Double Jeopardy curve for your market share.
  2. **Duplication of Purchase Check:** Measure the percentage of your buyers who also buy Competitor B (`b_AB`). Expected buyer sharing is proportional to Competitor B's penetration (`D * Penetration_B`, where `D` is the category duplication coefficient). Only deviations materially above expected sharing indicate a true sub-market partition or direct substitute rival.
- **When to use:** Diagnosing whether growth is constrained by penetration versus loyalty, and identifying true competitive substitutes from panel or customer purchase data.
- **Failure mode:** Pouring budget into loyalty programs to force small-brand buyers to behave like market-leader buyers, violating empirical Double Jeopardy baselines.

## 2. Retail Offtake vs. Shipment Audit (Sell-In vs. Sell-Through)

- **Source:** A.C. Nielsen (retail audit methodology)
- **Core rule / steps / formula:**
  1. Separate factory shipments (sell-in) from actual end-consumer demand (sell-through) across distribution points.
  2. Compute true consumer demand with:
     `Consumer Offtake = Beginning Inventory + Retail Purchases - Ending Inventory`
  3. Compute category share with:
     `Category Market Share = Brand Offtake / Total Category Offtake`
  4. Compare sell-in against sell-through every reporting period to flag channel stuffing or stockout masking before forecasting production or media spend.
- **When to use:** Diagnosing revenue spikes or dips in retail, CPG, wholesale, or partner-distributed channels.
- **Failure mode:** Mistaking promotional channel-loading or distributor restocking (sell-in) for genuine consumer demand growth, triggering sudden post-promotion revenue cliffs.
