# Canon Frameworks: `11-email-channel`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Engagement-Based Sunsetting and Inbox-Placement Hygiene Protocol

- **Source:** Chad White, *Email Marketing Rules*
- **Core rule / steps / formula:**

Optimize for Inbox Placement Rate (not just Delivery Rate) using four operational rules:
1. Authenticate SPF, DKIM, and DMARC cleanly on every sending domain.
2. Segment by recency of engagement (active 0 to 90 days vs unengaged 90 to 180+ days).
3. Run an automated re-engagement check on unengaged subscribers and automatically sunset (suppress) non-responders before ISP spam-complaint rates exceed 0.1%.
4. Align opt-in friction (single vs double opt-in) to acquisition source quality.

- **When to use:** Managing any recurring email program with >5,000 subscribers, declining open/click rates, or Gmail/Yahoo promotions and spam-folder issues.
- **Failure mode:** Continuing to blast the entire unengaged list to maximize send volume, burning domain reputation so even active buyers land in spam.
