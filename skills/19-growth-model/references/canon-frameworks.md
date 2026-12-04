# Canon Frameworks: Growth Model

Operational playbooks from marketing canon that complement [methods.md](methods.md) and [growth-model-guide.md](growth-model-guide.md).

## 1. Bass Diffusion Adoption Forecast

- **Source:** Frank Bass (*A New Product Growth for Model Consumer Durables*, 1969)
- **Core rule / steps / formula:**
  1. Forecast cumulative adoption `F(t)` and period sales `S(t)` for a new product or emerging category using three parameters:
     - `m` = total addressable market potential (buyers).
     - `p` = coefficient of innovation (external influence such as ads, PR, and outbound; typical range `0.005-0.03`).
     - `q` = coefficient of imitation (internal influence such as word of mouth and social proof; typical range `0.30-0.50`).
  2. Model the adoption hazard rate and peak timing:
     - Hazard rate: `f(t) / (1 - F(t)) = p + q * F(t)`
     - Peak adoption timing: `t* = ln(q / p) / (p + q)`
  3. Calibrate `p` and `q` from early launch periods or analogous category histories to project S-curve inflection and peak demand.
- **When to use:** Forecasting demand, inventory, or revenue trajectories for a new product launch or emerging category where linear extrapolation fails.
- **Failure mode:** Extrapolating early exponential growth linearly past the S-curve inflection point `t*`, causing severe over-hiring, excess inventory, or unreachable revenue targets.
