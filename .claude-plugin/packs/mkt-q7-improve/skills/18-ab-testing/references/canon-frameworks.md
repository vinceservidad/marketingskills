# Canon Frameworks: A/B Testing

Operational playbooks from marketing canon that complement [methods.md](methods.md), [ab-testing-guide.md](ab-testing-guide.md), and [testing-classics.md](testing-classics.md).

## 1. Trustworthy Experimentation Suite (OEC, SRM Check, Guardrails, and Twyman's Law)

- **Source:** Ron Kohavi (*Trustworthy Online Controlled Experiments*)
- **Core rule / steps / formula:**
  Enforce four mandatory validity gates on every online experiment:
  1. **OEC (Overall Evaluation Criterion):** Define one composite long-term value metric before launch so teams cannot cherry-pick across 12 metrics after seeing results.
  2. **SRM (Sample Ratio Mismatch) Check:** Run a chi-squared test comparing expected versus actual variant traffic split (for example, 50/50). If `p < 0.001`, invalidate the entire test immediately because assignment, redirect, telemetry, or bot filtering is broken.
  3. **Guardrail Metrics:** Track latency, refund rate, cancellation/churn, and error rate alongside primary conversion so short-term wins cannot erode long-term trust.
  4. **Twyman's Law:** Treat any unusually large or surprising lift (such as >20% on a mature flow) as a probable tracking or SRM defect until verified independently.
- **When to use:** Designing and reviewing every A/B test on websites, pricing pages, checkout flows, or in-app paywalls.
- **Failure mode:** Shipping a fake "+35% conversion lift" caused by an SRM assignment bug or a dark-pattern change that spikes cancellations 30 days later.

## 2. CUPED Variance Reduction and Experimentation Maturity Gate

- **Source:** Lukas Vermeer (Booking.com / Vista experimentation architecture)
- **Core rule / steps / formula:**
  1. **CUPED (Controlled-experiment Using Pre-Experiment Data):** On repeat or returning-user flows, adjust the post-experiment outcome using pre-experiment user behavior (`X`) as a covariate:
     `Y_cuped = Y - theta * (X - E[X])`
     This reduces metric variance and cuts required sample size or runtime by 20%-50% without sacrificing statistical rigor.
  2. **Experimentation Maturity Gate:** Match testing complexity to team maturity:
     - **Crawl:** Pass an A/A test and enforce SRM checks before trusting any new testing tool.
     - **Walk:** Maintain a centralized experiment log and mandatory guardrail metrics.
     - **Run:** Deploy CUPED variance reduction and automated long-term holdouts.
- **When to use:** High-traffic repeat-visitor sites or apps facing long test runtimes, or teams deploying a new experimentation platform.
- **Failure mode:** Running underpowered tests for months on returning-user cohorts without covariate variance reduction, or trusting a newly installed A/B tool without passing an A/A sanity check first.
