# Canon Frameworks: `11-seo`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Algorithm Volatility and Update Correlation Protocol

- **Source:** Barry Schwartz (Search Engine Roundtable)
- **Core rule / steps / formula:**

Before touching a site after an organic traffic drop, separate Google-side shifts from site-side defects:
1. Plot daily Google Search Console clicks and impressions against confirmed and unconfirmed Google update dates and SERP volatility sensors.
2. Check whether competitor domains in the same SERP moved inversely on the exact same date.
3. If correlated with a core update, wait until rollout completes (2 to 3 weeks) before diagnosing quality or intent shifts; if uncorrelated, immediately audit recent site deployments, robots/canonicals, and tracking.

- **When to use:** Responding to sudden (>15%) organic traffic or ranking swings in Google Search Console.
- **Failure mode:** Panicking mid-rollout and rewriting URLs, deleting pages, or disavowing links when the drop was a temporary update tremor or a tracking bug.

## 2. Crawl-Index-Serve Technical SEO Diagnostic Pipeline

- **Source:** John Mueller (Google Search Central)
- **Core rule / steps / formula:**

Diagnose why a page fails to rank strictly in Google's 5-stage pipeline order:
1. **Crawlability:** HTTP 200 status, `robots.txt`, server logs, crawl budget.
2. **Indexability:** `noindex` tags and GSC URL Inspection.
3. **Canonicalization:** Self-referencing canonicals and duplicate consolidation.
4. **Rendering:** Client-side JS parity between raw HTML and rendered DOM.
5. **Quality and Relevance:** Search intent, internal links, E-E-A-T.
Never optimize Stage 5 until Stages 1 to 4 pass clean.

- **When to use:** Auditing non-ranking pages, JavaScript-heavy web apps, or post-redesign organic visibility losses.
- **Failure mode:** Rewriting copy and building backlinks to pages blocked by canonical mismatches, JS rendering failures, or accidental `noindex` headers.

## 3. Skyscraper Link-Earning Technique and APP Intro Formula

- **Source:** Brian Dean (Backlinko)
- **Core rule / steps / formula:**

Execute link-earning content in three steps:
1. Find a commercial or informational topic with a ranking page that already has 50+ referring domains (proving link demand).
2. Create a demonstrably superior asset (fresher data, deeper actionable steps, clearer visuals, original examples).
3. Run personalized outreach to the exact sites linking to the outdated or weaker original, showing the specific value upgrade.
Pair with the **APP Intro** (Agree with reader pain -> Promise a specific solution -> Preview the proof/steps) in the first 75 words to reduce pogo-sticking.

- **When to use:** Building high-authority editorial backlinks to pillar guides, original studies, or commercial-adjacent hubs without buying links.
- **Failure mode:** Sending templated 'my post is longer than theirs' spam emails for a marginally reworded article that gives editors zero real reason to swap links.

## 4. E-E-A-T Audit and Core Update Recovery Framework

- **Source:** Lily Ray
- **Core rule / steps / formula:**

Audit sites (especially YMYL: health, finance, legal, ecommerce) across four concrete proof pillars:
1. **Experience:** First-hand photos, test data, original screenshots, and case proof (not AI-synthesized summaries).
2. **Expertise:** Named author bios with verifiable credentials and author schema linked to real profiles.
3. **Authoritativeness:** Earned citations and mentions from recognized industry outlets and peers.
4. **Trustworthiness:** Clear editorial and fact-check policy, transparent ownership and contact info, refund and security policies, and positive third-party reviews.
Remediate gaps and wait for the next core update to measure recovery.

- **When to use:** Auditing YMYL or affiliate/content sites hit by Google Core Updates, or hardening a content program against low-quality content demotion.
- **Failure mode:** Treating E-E-A-T as a quick meta-tag tweak or fabricating fake author personas instead of publishing genuine first-hand expertise and verifiable credentials.
