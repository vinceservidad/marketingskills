# Canon Operational Frameworks: Checkout

Actionable canon framework for checkout conversion and registration-gate removal. Treat as a testable hypothesis until validated against the store's own checkout funnel and completed-order data.

## 1. Compulsory-Registration Friction Audit ("The $300 Million Button")

- **Author / Source:** Jared Spool (UIE, "The $300 Million Button")
- **Core Rule / Steps / Formula:**
  1. Audit the transition between Cart and Shipping/Payment for forced account creation, mandatory password setup, or ambiguous "Register vs Login" walls.
  2. Never require first-time buyers to register or set a password before paying. Default to Guest Checkout with plain, action-clear copy ("Continue" or "Continue as guest" rather than "Register").
  3. Capture only the email address needed for order confirmation, receipt, and tracking during checkout.
  4. Move optional account creation (1-click password setup or magic-link account save) to the post-purchase confirmation page after payment clears.
  5. For subscriptions that require self-serve cancellation or skip/pause access, ensure passwordless email-link login or post-purchase credential setup preserves that access without blocking initial payment.
- **When to Use:** Auditing ecommerce checkout abandonment, especially when funnel exports show a sharp drop between Cart and Shipping/Payment among new visitors (which blended returning-buyer rates can mask).
- **Failure Mode:** Forcing new buyers through a "Register vs Login" wall to pad CRM account counts, sacrificing 15-45% of completed orders and inflating acquisition cost.
