# TikTok Ads, LinkedIn Ads and YouTube Ads Buying Playbook

Use alongside [paid-social-guide.md](paid-social-guide.md) when planning or auditing non-Meta paid social and video channels. Platform UI labels, minimum audience thresholds, format limits, and automated campaign names change frequently; verify in official platform help docs (cite URL and date) or mark *to confirm*.

## 1. TikTok Ads (native fit, Spark Ads and fatigue triage)

- **Creative and native fit hypothesis:** Test full-screen vertical (`9:16`) assets built in the visual language of the feed (native captions, natural pacing, 1-to-2-second pattern-interrupt or spoken hook, trending or creator voice audio) against polished brand cuts as an empirical hypothesis (`09-ad-creative`, `09-hooks`), rather than assuming cropped horizontal spots perform identically.
- **Spark Ads vs. standard In-Feed ads:** Spark Ads boost an authorized organic TikTok post using the creator's or brand's handle, preserving organic social engagement while carrying paid tracking. Verify handle authorization codes, paid-usage duration, and disclosure rules via `11-influencer` before launch. Inspect Smart+ automation vs. manual ad-group structure and Search Ads Toggle against current TikTok Ads Manager controls (*to confirm*).
- **Creative-level fatigue cadence:** Track frequency, CTR, and cost per business outcome **at the individual video ID level** (campaign averages hide dying winners propped up by newer ads). Set refresh triggers from the account's own observed decay curve rather than importing fixed Meta schedules; when replacing a fatigued video, change the concept, angle, or opening hook (`18-creative-testing`) rather than only re-uploading the same edit.

## 2. LinkedIn Ads (ABM, firmographic targeting and lead maturity)

- **Account-based targeting and match rates:** When targeting a defined ABM account list (`02-icp-persona`), confirm the uploaded company/contact match rate (LinkedIn Help documents 7-day matched-audience refresh windows and member privacy controls; verify current specs) before projecting reach or spend. Layer seniority, job function, or vetted titles inside matched accounts so budget concentrates on actual buying-committee roles instead of entire companies.
- **Firmographic attribute stacking:** Combine function, seniority, industry, and verified company-size bands (`10-40` vs. LinkedIn `11-50` bands can leak smaller firms unless job titles or exclusions filter them). Avoid stacking so many filters that estimated audience size drops below minimum delivery thresholds (verify LinkedIn's documented 300-member minimum audience rule).
- **Formats and Thought Leader Ads:** Choose formats by buyer communication job (`Single Image`, `Document / Carousel` for frameworks/checklists, `Video`, `Thought Leader Ads` sponsoring an executive/subject-matter post, `Conversation Ads` *to confirm*).
- **Lead quality and cohort maturity:** Keep **Lead Gen Form** leads and **website landing-page** leads in separate reporting rows with separate CRM conversion rates. On long B2B cycles, evaluate LinkedIn via CRM **lead-to-revenue cohorts** with open pipeline share visible (`17-unit-economics`) instead of judging prematurely on raw CPL or early closed deals.

## 3. YouTube Ads format selection and objective-matched measurement

Creative scripting and ABCD production rules live in `09-ad-creative` (`references/demand-gen-and-youtube-creative.md`). Use this matrix for buying, campaign objective alignment, and measurement:

| Format (*to confirm* in Google Ads) | Skip and length profile | Buying fit and measurement rule |
| --- | --- | --- |
| Skippable in-stream | Skip after 5s; <3 min recommended | Broad controlled reach or DR action; hook and value proposition must register inside seconds 1 to 5 |
| Non-skippable in-stream | No skip; 15s to 60s by subtype | Reserved for messages requiring full completion; never use non-skippable to force weak creative |
| Bumper | No skip; 5s to 6s | Single-point recall reinforcement alongside longer formats, not complex education |
| In-feed video | Thumbnail + title in Search/Watch Next/Home | Evaluated like intent browse: title and thumbnail control click-to-watch performance |
| YouTube Shorts | Vertical feed; instant swipe skip | Mobile-native vertical creative with zero guaranteed viewing window |
| Masthead | Reservation via Google rep (autoplay muted) | Mass timed launches only; verify reservation commitments and sound-off comprehension |

**YouTube measurement fit (never blend conversion types):**
- *Awareness:* Brand Lift (apply independent scrutiny and holdout verification; `17-incrementality`).
- *Consideration:* Directional engaged-view (5+ seconds active watch on YouTube) and assisted-conversion signals (graded `C1-C2`, never causal proof).
- *Direct response:* Verified store or CRM conversions; never sum view-through and click-through conversions into one "incremental conversions" column.
- *Platform-Comparable Conversions (directional social comparison, `checked 2026-12-06`; verify UI availability):* Isolates Demand Gen from Search/PMax DDA credit-splitting and includes view-through conversions so Demand Gen can be compared directionally against siloed paid-social platforms (`17-attribution`). Never sum with Search or PMax conversions (double counts), and treat strictly as `C0` platform reporting.
- *Three-tier Branded Search taxonomy (`checked 2026-12-06`):* Separate (1) **Overall Branded Searches** (Google Trends: macro demand trend, non-causal `C1`), (2) **Attributed Branded Searches (ABS)** (Google Ads metric linking ad exposure to brand searches within a **7-day default window**; `C0/C1` mid-funnel signal; **prerequisite: complete Brand Linking before launch**, *to confirm* current setup path), and (3) **Incremental Searches (Search Lift Study)** (randomized test-vs-control lift on brand, product-variant, or ambassador queries; inspect **normalized incremental searches per impression** and device splits).

### YouTube Creator Partnerships & Partnership Ads Boost workflow

Use creator videos across retail, B2B, lead gen, and complex/high-consideration offers; prioritize **audience alignment over raw follower count** (nano and micro creators perform well when their audience matches the ICP). Creator contracting and disclosure compliance stay in `11-influencer`; ABCD creative scripting stays in `09-ad-creative`.

| Step | Google Ads workflow (*to confirm* current UI labels) | Operational rule & guardrail |
| --- | --- | --- |
| 1. Discover & source | `Tools > Shared Library > Creator Partnerships` (Gemini-assisted search across YouTube Partner Program; surfaces existing organic brand-mention videos, Creator Lists, Open Call briefs, and Creator Partnerships API) | Start with existing organic brand mentions or cast a wide net across multiple creators rather than betting on one creator. |
| 2. Link & boost (Brand Partner Access) | Initiate linking handshake in Google Ads or inside the Demand Gen asset picker -> creator approves in YouTube Studio | Linked sponsored videos boost as co-branded **Partnership Ads** (brand logo + creator avatar, dual click targets on Shorts and In-stream) across **Demand Gen, Performance Max, Video Action, Video Reach, Video View, and App campaigns** (plus direct boosting of YouTube Shopping Affiliate videos in Demand Gen). |
| 3. Brief & compliance | Share looser creative specs than owned media; disclose mandatory regulatory disclaimers upfront | A/B test evidence shows over-scripted briefs produce flat, identical videos; avoid heavy post-delivery edits that strip creator voice. Linked creator ads inherit all Google Ads policies (certifications, age-gating, disclaimers). |
| 4. Report & build audiences | Unified organic + paid KPI reporting; creator-viewer custom audience segments | Evaluate with Brand Lift, Search Lift, and Conversion Lift rather than click-only metrics. Use creator-viewer segments for remarketing, lookalikes, and incrementality tests. Google reports that Creator partnerships boost on YouTube Shorts inventory delivered an average **30% increase in conversion lift** for Demand Gen campaigns while maintaining CPA efficiency (Google data, global, January 2025 to January 2026; first-party: https://blog.google/products/ads-commerce/demand-gen-drop-march-2026/, checked 2026-12-08); Google's aggregate, not an account forecast. |

### Video enhancements and creative refresh discipline

- **Video enhancements (Demand Gen):** Automated video resizing, shortening, and generation have no lift figure confirmed against Google's own documentation (*to confirm* before quoting one). Audit AI-generated variants individually in asset reporting (keep or pause each variant) and use **Shareable Previews** for pre-launch brand QA.
- **Refresh only on measured asset decline (never a fixed calendar):** Do not swap YouTube or Demand Gen creatives on a blanket schedule (such as every X weeks). Fatigue varies by format, inventory, and audience. Check **asset reporting** for a marked performance decline compared to when the asset was fresh at launch. Keep high-traffic winners running while layering new assets in gradually; remove/replace an asset only when hitting ad capacity AND the asset shows clear decline.

## Sources

- TikTok Business Help Center; LinkedIn Marketing Solutions Help (Matched Audiences and Targeting specifications); Google Ads Help (About video ad formats; Creator Partnerships / Partnership Ads; verify current specs with URL and date).
- `@GoogleAds` (2026-04-22), *Why your Google Ads strategy needs the voice of YouTube Creators*: `https://www.youtube.com/watch?v=4uWQnNg9Mko`
- `@GoogleAds` (2026-05-06), *On-brand, at scale: Driving performance with AI creative*: `https://www.youtube.com/watch?v=l-apt4Yb0aw`
- `@GoogleAds` (2026-05-21), *Google Marketing Live 2026 in under 15 minutes*: `https://www.youtube.com/watch?v=HjMHj0uLI1k`
- `@GoogleAds` (2026-10-01), *Demand Gen campaign creative, explained: asset variety, testing, and fatigue*: `https://www.youtube.com/watch?v=yz-ui2LSMtQ`
- Accelerate with Google / `@GoogleAds` (2026-10-12, checked 2026-12-06), *YouTube Foundation: Convert Demand with AI-Powered Demand Gen*: `https://business.google.com/en-all/accelerate/resources/articles/discover-how-to-unlock-new-growth-channels-and-convert-high-intent-consumers/` and `https://www.youtube.com/watch?v=qJFkeHD-11s`
