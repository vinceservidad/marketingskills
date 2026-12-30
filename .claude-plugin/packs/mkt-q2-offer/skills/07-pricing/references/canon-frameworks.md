# Canon Frameworks: Pricing

Operational playbooks from marketing canon that extend `references/pricing-guide.md`.

## Razor-and-Blades (Captive Consumable) Pricing Model
- **Source:** King Gillette
- **Core rule / steps / formula:**
  1. Separate the offer into a **Base Durable / Platform** (low or subsidized upfront price to maximize adoption) and **High-Margin Recurring Consumables / Add-Ons** (blades, refills, usage credits, maintenance).
  2. Verify three mandatory economic gates before launching:
     - **Lock-in / Switching Barrier:** proprietary interface, IP, ecosystem, or workflow lock-in prevents third-party generic refills from capturing the margin.
     - **Consumable Payback:** `(Consumable Gross Margin per Period x Expected Retained Periods) > (Base Hardware Subsidy + CAC)` within the target payback window.
     - **Usage Floor:** verify active consumption frequency so subsidized base units do not sit idle.
- **When to use:** Hardware plus consumables, platform plus usage credits, or implementation plus managed-retainer pricing models.
- **Failure mode:** Subsidizing base hardware or onboarding without enforceable consumable lock-in, allowing low-cost knockoffs or DIY alternatives to capture the recurring margin.

## Conjoint Analysis (Attribute & Price Trade-Off Modeling)
- **Source:** Paul Green
- **Core rule / steps / formula:**
  1. Select 4-6 key decision attributes (including Price) with 2-4 concrete levels each.
  2. Present target buyers (`n >= 150-300` per key segment) with Choice-Based Conjoint (CBC) cards forcing trade-offs between realistic multi-attribute bundles plus a "None" option.
  3. Estimate part-worth utilities per level and calculate relative attribute importance and marginal willingness-to-pay (WTP) per feature (`Delta Utility / Price Utility Slope`).
  4. Simulate market-share and profit curves across candidate bundle and price combinations before shipping.
- **When to use:** Setting multi-feature tier bundles, launching a new product line, or resolving internal disputes over which features justify a price increase.
- **Failure mode:** Using naive "rate each feature 1-10" surveys (where respondents rate everything high and demand the lowest price) or including more than 7 attributes, causing respondent fatigue and noisy utilities.

## Price-Profit Sensitivity & Price-War Defense Playbook
- **Source:** Hermann Simon
- **Core rule / steps / formula:**
  1. **Discount Break-Even Math:** before approving any discount, compute the unit volume lift required to hold contribution profit flat:
     `Required Volume Lift % = Discount % / (Contribution Margin % - Discount %)`
     (At 40% contribution margin, a 10% price cut requires +33.3% unit volume just to break even on profit; a 1% price increase typically lifts profit 2-4x more than a 1% volume gain.)
  2. **Price-War Defense:** never match an aggressive rival's across-the-board price cut. Respond structurally via:
     - **Price Fencing:** targeted discounts only to at-risk segments.
     - **Unbundling:** strip features to hit a lower entry price.
     - **Fighter Brand / Tier:** ring-fenced low-price SKU protecting core margin.
- **When to use:** Evaluating promotional discounts, responding to a competitor price cut, or modeling annual price increases.
- **Failure mode:** Cutting list prices across the board to chase top-line volume, permanently resetting buyer reference prices and collapsing net profit.

## Economic Value Estimation (EVE), Price Waterfall & Price Fencing
- **Source:** Thomas Nagle
- **Core rule / steps / formula:**
  1. **EVE Formula:**
     `Total Economic Value = Reference Value (price of next-best alternative) + Positive Differentiation Value (quantified revenue gain or cost saved) - Negative Differentiation Value (switching or learning cost)`
     Set target price to capture a defensible share (typically 20%-50%) of net Differentiation Value above Reference Value.
  2. **Price Waterfall Audit:** map every off-invoice leak from `List Price -> Invoice Price -> Pocket Price` (volume rebates, payment terms, free freight, promo allowances, unbilled support) to stop hidden margin erosion.
  3. **Price Fencing:** segment willingness-to-pay legally using enforceable fences (buyer ID, purchase volume/timing, usage caps, or feature gates) rather than ad-hoc rep discounting.
- **When to use:** B2B, SaaS, or differentiated product pricing where cost-plus pricing leaves value on the table or sales-rep discounting erodes realized margin.
- **Failure mode:** Confusing list price with pocket price (ignoring 15%-25% waterfall leakage) or pricing purely on internal COGS instead of quantified economic value vs. the next-best alternative.

## Leaders-Fillers-Killers Packaging Matrix & WTP-First Pricing
- **Source:** Madhavan Ramanujam
- **Core rule / steps / formula:**
  1. Validate Willingness-to-Pay (WTP) before locking product scope or engineering build (design the product around the price, not vice versa).
  2. Classify every feature via buyer WTP and value-driver research into three buckets:
     - **Leaders:** high-WTP drivers that make buyers open their wallet; place in core and upper tiers to drive Good-Better-Best (G-B-B) self-selection and upgrades.
     - **Fillers:** low-WTP, low-cost nice-to-haves; bundle freely to increase perceived breadth.
     - **Killers:** features valued by < 20% of buyers that actively depress WTP or add cost and complexity; strip out of core bundles and sell as separate add-ons (or cut entirely).
  3. Structure G-B-B tiers so each step up is anchored by a distinct Leader feature.
- **When to use:** Designing SaaS or subscription tiers, product bundles, or diagnosing why a feature-packed plan fails to convert.
- **Failure mode:** Stuffing a Killer feature (wanted by a vocal minority) into the core package, raising cost and alienating the 80% who refuse to pay for it.

## Veblen / Prestige Pricing & Anti-Discounting Rule
- **Source:** Thorstein Veblen
- **Core rule / steps / formula:**
  1. In status-signaling, luxury, or high-trust advisory categories, test whether price acts as a quality and status cue (positive price elasticity).
  2. Where prestige signaling drives demand, set prices visibly above category medians, enforce strict no-discounting policies, and pair price with scarcity and curation rather than promotional markdowns.
- **When to use:** Pricing luxury goods, executive or high-ticket services, flagship tiers, or identity-signaling consumer brands.
- **Failure mode:** Running frequent 20%-40% discount promotions on a prestige offer, which destroys its signaling value and shrinks demand among best-fit buyers.

## Mental Accounting & Transaction Utility Framing
- **Source:** Richard Thaler
- **Core rule / steps / formula:**
  Apply Thaler's 4 hedonic editing rules to pricing and packaging:
  1. **Integrate losses:** bundle shipping, setup, and add-on fees into one clean all-in price.
  2. **Segregate gains:** itemize bonuses, perks, and value components separately.
  3. **Decouple payment from consumption:** use prepaid, subscription, or all-inclusive framing to reduce the pain of paying per use.
  4. **Re-bucket the mental account:** anchor price against a painless daily or investment bucket rather than a painful lump-sum expense.
- **When to use:** Structuring bundles, SaaS billing cadence, shipping and fee presentation, and price framing.
- **Failure mode:** Nickel-and-diming buyers with separate surprise fees at checkout (segregating losses) or lumping all bonuses into one vague line item (integrating gains).

## EDLP (Everyday Low Prices) vs. Hi-Lo Promotional Pricing Decision Rule
- **Source:** Sam Walton
- **Core rule / steps / formula:**
  1. Choose explicitly between **EDLP** (permanently low, predictable base prices funded by structural cost advantage, eliminating constant sales and coupons) and **Hi-Lo** (higher anchor prices with periodic promotional drops).
  2. Use **EDLP** only when you hold a verifiable operational or supply-chain cost advantage and want to maximize repeat purchase trust and lower promo overhead.
  3. Use **Hi-Lo** when you lack the lowest-cost structure and need promotional spikes to capture price-sensitive deal hunters while preserving margin on full-price buyers. Never mix half-hearted EDLP with constant "20% off" popups.
- **When to use:** Setting foundational pricing strategy for retail, ecommerce, SaaS, or subscription brands deciding how to handle discounting.
- **Failure mode:** Training customers to never buy at full price via constant Hi-Lo sales without a high enough anchor, or attempting EDLP without the structural cost advantage to survive margin compression.
