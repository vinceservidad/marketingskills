# Canon Operational Frameworks: Sign-up

Actionable canon framework for reducing form and registration friction across mobile and desktop sign-up flows.

## 1. Mobile-First & Web Form Friction Reduction Rules

- **Author / Source:** Luke Wroblewski (*Web Form Design*, *Mobile First*)
- **Core Rule / Steps / Formula:**
  1. **Single-column layout only:** Eliminate multi-column fields so eye path moves strictly top-to-bottom without zigzagging.
  2. **Top-aligned labels:** Place field labels directly above inputs (never rely solely on placeholder text that disappears on focus) for fastest visual scan speed and mobile legibility.
  3. **Cut or defer non-essential fields:** Strip every field not strictly required for account creation, legal compliance, or qualification; move secondary profiling questions to post-signup progressive onboarding.
  4. **Match HTML input types to mobile keyboards:** Use explicit `email`, `tel`, `numeric`, and autofill attributes so mobile users get the exact keyboard and OS autofill without switching layouts.
  5. **Real-time inline validation on blur:** Show clear, specific error recovery next to the offending field immediately after leaving it, and never clear the rest of the form on submit error.
  6. **Thumb-zone primary CTA:** Place the single primary submit button in the natural mobile thumb zone with high visual contrast and clear next-step copy.
- **When to Use:** Designing or optimizing account registration, free-trial sign-ups, demo-request forms, and mobile lead-capture flows.
- **Failure Mode:** Shipping multi-column desktop forms with placeholder-only labels and cryptic top-of-page error resets that cause >50% mobile form abandonment.
