# Canon Frameworks: Dashboard

Operational playbooks from marketing canon that complement [methods.md](methods.md) and [dashboard-guide.md](dashboard-guide.md).

## 1. Data-Ink Ratio and Lie Factor Audit

- **Source:** Edward Tufte (*The Visual Display of Quantitative Information*)
- **Core rule / steps / formula:**
  1. **Maximize Data-Ink Ratio:** Strip 3D effects, heavy gridlines, decorative gauges, and background fills so more than 80% of the visual ink directly encodes data.
  2. **Enforce Lie Factor bounds:** Check every chart against:
     `Lie Factor = (Size of effect shown in graphic) / (Size of effect in data)`
     Keep Lie Factor between `0.95` and `1.05`. Never truncate bar-chart baselines or use misleading area scaling that exaggerates small movements.
  3. **Use Small Multiples:** Place identical-scale mini-charts side by side to compare cohorts, channels, or geographies cleanly instead of stacking cluttered multi-axis charts.
- **When to use:** Designing executive marketing dashboards, board decks, campaign post-mortems, and case-study data visuals.
- **Failure mode:** Presenting truncated-axis charts or cluttered vanity gauges that mislead leadership into over-investing in flat channels or missing cohort decay.

## 2. Digital Marketing and Measurement Model (DMMM) and 10/90 Rule

- **Source:** Avinash Kaushik (*Web Analytics 2.0*)
- **Core rule / steps / formula:**
  1. Build every dashboard top-down in five linked columns:
     - **Business Objectives:** At most 3 concrete commercial objectives.
     - **Goals:** Specific measurable goals supporting each objective.
     - **KPIs:** Primary metrics that prove whether each goal is met.
     - **Targets:** Numeric thresholds set before launch that define success or failure.
     - **Segments:** Critical slices (channel, device, new vs. returning, cohort) so no metric is ever reported as a single unsegmented site-wide average.
  2. **10/90 Resource Rule:** Allocate roughly 10% of analytics budget to tools and 90% to human analysts and decision-making capacity.
- **When to use:** Designing a marketing KPI dashboard, quarterly measurement plan, or auditing bloated reporting decks filled with vanity averages.
- **Failure mode:** Building bottom-up "data puke" dashboards showing 40 unsegmented metrics with no targets or decision thresholds.
