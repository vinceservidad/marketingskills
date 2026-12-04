# Canon Frameworks: Attribution

Operational playbooks from marketing canon that complement [methods.md](methods.md) and [attribution-guide.md](attribution-guide.md).

## 1. Adstock Carryover and Half-Life Decay Model

- **Source:** Simon Broadbent (*Accountable Advertising*)
- **Core rule / steps / formula:**
  1. Model cumulative advertising pressure over time using exponential decay rather than treating each period's spend in isolation:
     `Adstock_t = Spend_t + lambda * Adstock_{t-1}`
     where `0 < lambda < 1` is the period-to-period retention factor.
  2. Convert retention factor to half-life (`Half-Life = ln(0.5) / ln(lambda)`): for example, `lambda = 0.5` equals a 1-period half-life, while `lambda = 0.7` equals roughly 2 periods.
  3. Calibrate `lambda` by channel inside Marketing Mix Modeling (MMM) or time-series ROI analysis: use shorter retention factors for high-intent paid search and direct response, and longer retention factors for video, TV, audio, and brand channels.
- **When to use:** Evaluating multi-week media ROI, estimating post-campaign carryover sales, and setting flighting gaps without undercounting delayed response.
- **Failure mode:** Crediting only same-week spend for sales, which systematically undervalues upper-funnel brand channels and triggers premature budget cuts while carryover is still paying off.
