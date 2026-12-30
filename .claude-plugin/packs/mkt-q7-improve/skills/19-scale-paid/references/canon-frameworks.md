# Canon Frameworks: Scale Paid

Operational playbooks from marketing canon that complement [methods.md](methods.md), [scale-paid-guide.md](scale-paid-guide.md), and [meta-and-google-scaling-playbook.md](meta-and-google-scaling-playbook.md).

## 1. Marginal vs. Average CPA/ROAS Bid-Curve Rule

- **Source:** Hal Varian (Generalized Second-Price auction economics)
- **Core rule / steps / formula:**
  1. In Generalized Second-Price (GSP) ad auctions, incremental clicks cost more than average clicks (`Marginal CPA > Average CPA`). Never approve a bid or budget increase solely because blended Average ROAS looks profitable.
  2. Compute marginal cost for each proposed budget or bid step:
     `Marginal CPA = (Delta Spend) / (Delta Conversions)`
  3. Scale spend only while `Marginal Contribution Margin >= Marginal CPA` (incremental profit > 0). Stop or roll back the moment marginal conversions turn net-negative, even if account-wide average ROAS still looks green.
- **When to use:** Deciding whether to raise Google or Meta budgets, loosen tCPA/tROAS targets, or bid up from Position 3 to Position 1.
- **Failure mode:** Scaling spend by 50% because average ROAS is 4.0x when the incremental 50% spend actually yields 1.1x marginal ROAS and destroys total net profit.
