# Canon Operational Frameworks: CRO Audit

Actionable canon frameworks for diagnosing page drop-off, triaging conversion leaks, and prioritizing tests from evidence. Treat each framework as a diagnostic structure for generating testable hypotheses, never as proof of causality on its own.

## 1. Observational Entry-Zone & Physical/Spatial Friction Audit (Decompression Zone & Dwell Time)

- **Author / Source:** Paco Underhill (*Why We Buy*)
- **Core Rule / Steps / Formula:**
  1. Audit conversion environments through direct behavioral observation (session replays, scroll maps, or in-store tracking) rather than relying on self-reported surveys.
  2. **Decompression Zone:** Buyers need a brief orientation transition on arrival. Never bury critical offers, dense fine print, or aggressive modal overlays in the first second (or first 10 feet of a physical space) before attention stabilizes.
  3. **Friction and Crowding Removal ("Butt-Brush" Rule):** Eliminate cramped tap targets, overlapping popups, sticky bars blocking copy, and awkward mobile layouts that trigger immediate exit.
  4. **Dwell-Time and Interaction Ratio:** Measure how long right-fit visitors spend interacting with product proof (galleries, calculators, interactive demos, comparison toggles) and remove barriers to hands-on exploration, which correlates with conversion.
- **When to Use:** Auditing high-bounce landing or product entry zones, mobile viewports, retail stores, pop-ups, and trade-show booths.
- **Failure Mode:** Cramming promotions, cookie/newsletter popups, and dense copy into the immediate entry frame, causing visitors to bounce before orienting to the core offer.

## 2. Gulf of Execution & Evaluation Audit (Affordances & Signifiers)

- **Author / Source:** Don Norman (*The Design of Everyday Things*)
- **Core Rule / Steps / Formula:**
  1. Diagnose interactive page and funnel drop-off across two distinct gaps:
     - **Gulf of Execution:** Can a first-time visitor immediately see what action to take? Check explicit signifiers: buttons look clickable, inputs look editable, selectable options look selectable, and the next step is unambiguous.
     - **Gulf of Evaluation:** Immediately after clicking, toggling, or submitting, does the interface return clear, unmistakable feedback confirming what changed or what failed?
  2. Fix missing signifiers, broken affordances, and silent or ambiguous error states as defects before running persuasion or copy A/B tests.
- **When to Use:** Auditing high-drop-off interactive flows, SaaS onboarding, configurators, pricing toggles, multi-step forms, and checkout controls.
- **Failure Mode:** Treating an interaction or signifier defect as a copywriting or offer problem, causing A/B copy tests to return flat nulls while users stay stuck on the UI.

## 3. CRE Money-First Funnel Triage & Non-Buyer Objection Mining

- **Author / Source:** Karl Blanks & Ben Jesson (Conversion Rate Experts, *Making Websites Win*)
- **Core Rule / Steps / Formula:**
  1. Prioritize CRO work strictly from the bottom of the funnel upward ("closest to the money"): Checkout/Order -> Pricing -> Product/Sales Page -> Landing Page -> Traffic, so wins compound immediate revenue.
  2. For each leaky high-value step, trigger a short on-page exit/non-buyer poll ("What stopped you from buying today?") and mine live-chat transcripts, support tickets, and sales-call logs to isolate the top 3 recurring objections.
  3. Build a bold "radical challenger" test variant that addresses the top objections, clarity gaps, and missing proof together rather than spending months testing tiny cosmetic tweaks (such as button colors).
  4. Validate the challenger against the control in a properly powered split test with downstream order/revenue guardrails.
- **When to Use:** Starting a CRO program on a site with limited traffic where small incremental micro-tests will never reach statistical significance or move realized revenue.
- **Failure Mode:** Spending months testing homepage hero colors while checkout has a 70% drop-off and top buyer objections on the pricing or product page go completely unanswered.

## 4. ResearchXL 6-Source Conversion Audit & PXL Objective Prioritization

- **Author / Source:** Peep Laja (CXL, ResearchXL & PXL Framework)
- **Core Rule / Steps / Formula:**
  1. Generate CRO hypotheses only after synthesizing evidence across 6 research sources:
     - **Technical Analysis:** Cross-browser/device bugs, broken scripts, and page load speed by template.
     - **Heuristic Analysis:** Structured walkthrough for clarity, friction, anxiety, and distraction.
     - **Digital Analytics:** Funnel leaks segmented by device, traffic source, and new vs returning visitors.
     - **Mouse Tracking & Session Recordings:** Scroll depth, rage clicks, dead clicks, and field-level form drop-off.
     - **Qualitative Surveys:** On-page non-buyer polls and post-purchase buyer surveys (recent converters).
     - **User Testing:** Moderated or unmoderated task-completion sessions with target buyers.
  2. Rank resulting test hypotheses with **PXL** objective binary (0/1) criteria instead of subjective 1-10 scores: Is the change above the fold? Noticeable within 5 seconds? Backed by user testing? Backed by quantitative analytics? Running on a high-traffic page? Low engineering effort?
- **When to Use:** Running a full-site CRO audit or building a quarterly experimentation roadmap for any site with enough traffic (>10,000 monthly sessions) to run controlled tests.
- **Failure Mode:** Skipping technical and analytics checks and running opinion-based "best practice" tests that fail to move conversion because they target imagined problems.
