# Paid search: decision rules

## The outcome chain

1. **Primary business outcome:** what the business is paid for or what reliably leads to it (a qualified call, a client, a subscriber who stays past the second box).
2. **Conversion action to optimise for:** the nearest tracked event that stands for the outcome. A contact form that anyone can fill (job seekers, other industries, tiny businesses) counts noise as success. Import CRM-qualified outcomes where the platform supports it (to confirm), or at least use a stricter event.
3. **Signals:** impressions, clicks, CTR, CPC, quality score, ad strength, platform conversions. Diagnostic only.
4. **Economics:** allowable cost per outcome = value of a customer (price × margin × expected lifetime, from context) × the share the owner will spend. Unknown margin → write the formula and ask.

## Intent and awareness

| Search looks like | Intent | Awareness level | Usual decision |
| --- | --- | --- | --- |
| The business's name | Navigational | Product / most aware | Protect; cheap, defends against competitors bidding on the name (verify whether they do) |
| [service] for [the ICP], specialist, [category] pricing | Commercial / transactional | Solution aware | Core of the plan |
| [competitor] alternative, X vs Y | Commercial | Solution aware | Only with sourced, dated competitor facts and a page that compares honestly |
| How to fix [problem], template, checklist | Informational | Problem aware | Only to an existing free asset, with a cap; usually SEO's job |
| Generic service, cheap, near me (for a remote specialist), free | Mismatched | n/a | Exclude or negative |
| Jobs, careers, software, courses, other industries | Irrelevant | n/a | Negative |

Volume never overrides fit. A term with large volume that the ICP does not use, or whose searchers want a price the offer does not have, is excluded.

## Match types (concepts; verify current behaviour)

- **Exact:** narrowest; best when budget is small and intent is specific.
- **Phrase:** searches that include the meaning of the phrase.
- **Broad:** widest; relies on the platform's understanding and the conversion signal; risky with a weak or noisy conversion action.
- Close variants and how each match type behaves are set by the platform and change; cite the current documentation or mark *to confirm*.

## Negatives

- Add a negative for clearly irrelevant intent (jobs, free, other industries, different products) even with few clicks: the intent is the evidence.
- Do not add a negative for a relevant term just because it has not converted in a small sample; check intent, spend against the allowable cost and any assisted value first.
- Choose the negative's match type so it blocks the bad intent without blocking good searches (for example, *jobs* as a broad negative, not *agency*).

## Structure

- One intent theme per ad group, with its own ad message and landing page.
- Separate brand from non-brand; separate solution-aware from problem-aware.
- Geography, schedule, devices and networks (search partners, display expansion) are hypotheses; start narrow and state why.

## Reading a search terms report

- Total by term and by theme with `scripts/sum_by.py`; show clicks, cost, platform conversions and business outcomes side by side.
- Compute share of spend on irrelevant intent (calculated) and cost per qualified outcome on relevant intent.
- Small counts (one or two outcomes) are directional; say what spend or count would make a call.
- Maximise-clicks style bidding with broad match and a form-fill conversion tends to buy cheap, broad clicks (pattern to confirm, not proof).

## Pre-launch build order (before spending $1)

1. **Gate 1 (Strategy and economics):** Lock the core offer (`07-offer-design`), target segment (`02-segmentation`), promise and proof (`08-message-doc`), and allowable cost per business outcome (`17-unit-economics`).
2. **Gate 2 (Intent-matched landing pages):** Publish and QA dedicated destination pages whose headline, offer, and proof match each ad group's search intent (`12-landing-page`).
3. **Gate 3 (Conversion tracking and offline imports):** Verify Primary vs. Secondary conversion goals, Enhanced Conversions, CRM offline conversion imports (never raw form fills as Primary when CRM quality matters), auto-tagging, and UTMs (`17-tracking-plan`).
4. **Gate 4 (Account hygiene and compliance):** Verify billing, location presence settings, network exclusions (Display expansion and Search Partners off unless explicitly tested), and trademark/policy compliance (`20-compliance`).

Build inside Google Ads in this order (every object stays paused or in draft until owner approval):

1. Billing, auto-tagging, and verified Primary vs. Secondary Conversion Actions.
2. Live QA of each intent-matched destination landing page (`12-landing-page`).
3. Upload starter account and campaign negative keyword lists before spend goes live.
4. Draft Campaign (goal, Search network only unless tested, location presence, schedule, budget, initial bidding) -> Ad Groups (one intent theme each, exact/phrase keywords) -> RSAs and extensions/assets (`10-ad-copy`) with verified final URLs.
5. Pre-publish QA and explicit owner approval.
6. Publish, confirm live conversion tracking, and schedule the first search-terms review.

## Bidding and budget

- Bidding strategies that optimise for conversions need enough reliable conversion data; how much is a platform rule to confirm.
- While the signal is thin, cap cost per click or use manual control, and read search terms weekly (heuristic).
- The owner sets the budget. The plan proposes a test size from the allowable cost and the minimum outcomes needed to read (labelled heuristic).
- Keep and stop rules in cost per business outcome. Budget increases or coverage expansion: `19-scale-paid`. Capacity in `offer.md` caps scale.

## Platform claims

Match types, close variants, bidding strategies and their data needs, conversion imports and enhanced conversions, quality score, ad formats and asset rules, and policies change. For each one the plan relies on, cite the platform's own documentation `(first-party: <URL>, checked YYYY-MM-DD)`, note what the account shows, or mark *to confirm*. No third-party benchmarks.

## Authorisation

Creating campaigns, changing keywords, negatives, bids, budgets, conversion actions or goals, and pausing or enabling entities are live changes. Each needs the owner's explicit approval, exact scope, rollback, and a check of the account state afterwards (draft, saved, live, verified).

## Worked example: a paid search audit

Synthetic example. Brightway Cleaning is fictional and every figure below is invented to show the method; none of it is evidence about any real account. Read it for the order of the findings and the way each one is evidenced, not for the numbers.

### The situation

Brightway Cleaning sells commercial office cleaning contracts, not house or carpet cleaning. `context/offer.md` holds the Core offer. The owner set the allowable cost per qualified quote request at $150 in `inputs/economics.md`. `inputs/search-terms-2026-10.csv` is the search terms report for 2026-10-01 to 2026-10-31, one Search campaign, with qualified quotes matched from the CRM by the owner:

| search_term | clicks | cost_usd | conversions_platform | qualified_quotes_crm |
| --- | --- | --- | --- | --- |
| office cleaning services | 64 | 812.40 | 9 | 5 |
| commercial cleaning company | 41 | 566.10 | 6 | 3 |
| janitorial services near me | 30 | 351.00 | 4 | 1 |
| cleaning jobs | 22 | 148.50 | 0 | 0 |
| house cleaning | 35 | 297.50 | 5 | 0 |
| cleaning supplies wholesale | 12 | 96.00 | 0 | 0 |
| carpet cleaning | 18 | 189.00 | 2 | 0 |
| office cleaning checklist | 15 | 63.00 | 0 | 0 |

The account's only conversion action is a submission of the contact form, whatever the enquiry.

### What the audit file contains

Totals from `sum_by.py`, labelled *calculated*: 237 clicks, $2,523.50 cost, 26 platform conversions, 9 qualified quotes. All counts are small and one month long, so every cost per outcome below is directional.

#### Findings, ranked by impact

| # | Finding | Evidence | Impact for the period | Fix | Owner approval | Hand-off |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | The conversion action counts every contact form, so bidding learns from enquiries the business cannot serve. | 26 platform conversions against 9 qualified quotes (*calculated*); 7 of the 26 came from "house cleaning" and "carpet cleaning", services Brightway does not sell. | Not calculable in currency: it decides what the bidding optimises for, so it comes first. | Import qualified quotes from the CRM as the primary conversion and make the form submission secondary. | Yes: a conversion-goal change is a live change. | `17-tracking-plan` |
| 2 | Five search themes with no qualified quote took almost a third of the spend. | "cleaning jobs", "house cleaning", "cleaning supplies wholesale", "carpet cleaning" and "office cleaning checklist": 102 clicks, $794.00, 0 qualified quotes (*calculated*). | $794.00, 31.5% of the period's cost (*calculated*). | Add jobs, house, supplies, wholesale, carpet and checklist as negatives, each with this evidence. | Yes: negatives are a live change. | none |
| 3 | The relevant terms cost more per qualified quote than the owner allows. | Office cleaning services $162.48 (n=5), commercial cleaning company $188.70 (n=3), janitorial services near me $351.00 (n=1); $1,729.50 for 9 qualified quotes, $192.17 each (*calculated*). | $379.50 above the $150 allowance on 9 quotes (*calculated*). | Fix findings 1 and 2 first, then check that each term's landing page answers that search (`12-landing-page`) and re-read after the next full month. | No, until a bid or keyword change is proposed. | `12-landing-page` |

#### What not to change yet

- Do not pause "janitorial services near me": one qualified quote is too few to judge it.
- Do not raise the budget: the account is above the allowable cost on its relevant terms, and budget increases belong to `19-scale-paid`.

### Why this order

Finding 1 is first even though it has no currency figure, because findings 2 and 3 are only as good as the outcome the account is judged on. Waste is ranked by cost, and the excess over the allowable cost comes after it, because removing the waste changes what the relevant terms are left to do. The audit changes nothing in the account; each fix waits for the owner's approval.
