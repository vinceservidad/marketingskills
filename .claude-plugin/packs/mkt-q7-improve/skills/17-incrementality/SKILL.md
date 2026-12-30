---
name: 17-incrementality
description: Design holdout and geo-lift tests that measure what marketing spend really adds. Use for incrementality, geo tests, holdout tests, conversion lift studies, does this channel actually work.
metadata:
  section: "17 Measurement"
  covers: "Causal evidence ladder (C0-C5); Incrementality / geo-lift"
---
<!-- generated:rules:start -->
Before using this skill, read the bundled [operating rules](_shared/AGENTS.md). Label observed facts, calculations, inferences, assumptions and unknowns separately. Never invent benchmarks, results, margins, customer language or causality. Judge work by the primary business outcome (profit, realized revenue or qualified pipeline), not by ROAS, CTR or platform attribution. Get explicit approval before any live change to budgets, campaigns, tracking, offers or pages. Before any current claim about a platform, apply [PLATFORM-CURRENCY.md](_shared/PLATFORM-CURRENCY.md); use the terms in [GLOSSARY.md](_shared/GLOSSARY.md) and classify knowledge with [KNOWLEDGE-TAXONOMY.md](_shared/KNOWLEDGE-TAXONOMY.md).
<!-- generated:rules:end -->

# Incrementality

Incrementality asks what would have happened without the spend. A holdout or geo-lift test answers it by comparing a group or region that sees the marketing with one that doesn't. It works when the question is one decision, the groups are comparable and fixed before launch, the outcome is measured in the system of record, the test runs long enough to see an effect of the size that matters, and the read is honest about uncertainty. It fails when regions are picked after the fact, the test is stopped the day it looks good, platform conversions are the outcome, or one test is treated as a law for every season.

Save the test design as a Markdown file in `work/17-measurement/` when the required inputs are present. Creating this deliverable is part of the task, including requests worded as a question. Complete the file and its checks before replying with its path.

## Needs (read before writing)

Use the request and project evidence for the decision, marketing spend and outcome at the relevant region or group level.
- If present, also read `context/offer.md` → Price and model; spend, sales by region and week, platform reports, tracking notes and the decision in `inputs/`; any work in `work/17-measurement/17-attribution-*.md`, `17-unit-economics-*.md` or `work/18-experimentation/`.
- **When spend and aggregate store, subscriber or economics data exist:** Write the full draft. Calculate contribution margin and break-even incremental CAC only from the necessary inputs. Mark any duration scenario based on aggregate volume as provisional, with its assumptions. For geo-lift, record the advertiser's actual eligible geography and export requirements for weekly outcomes and spend; leave market assignments pending until eligibility, comparability, spillover and power can be checked.
- **No spend or outcome data:** Give a structural design in the reply, including the decision, proposed method, group assignment rule, store or CRM outcome, guardrails and read rule. Specify the eligible audience or geography and baseline outcome and spend exports needed to size the design. Ask the user to drop the exports in `inputs/` or paste them into chat. Leave duration, expected lift and group assignments open until evidence supports them. Wait for the data before saving a design file. End with the **Principle, framework, source** block.

## Process

For the named methods this skill owns, see [references/methods.md](references/methods.md).

Use [references/incrementality-guide.md](references/incrementality-guide.md) for holdout and geo-lift designs, choosing regions, sizing, duration, reading results and platform lift studies; [references/measurement-trifecta-and-meridian.md](references/measurement-trifecta-and-meridian.md) when connecting incrementality tests with attribution and Bayesian Marketing Mix Modeling (such as Google Meridian calibrated with lift priors); and [references/causal-ladder-and-lift-designs.md](references/causal-ladder-and-lift-designs.md) for grading claims on the C0 to C5 causal evidence ladder, selecting User Holdout vs. Geo-Lift vs. Platform Lift, and applying Meta Blueprint lift-study guardrails.

- See [references/canon-frameworks.md](references/canon-frameworks.md) for John Philip Jones's STAS (Short-Term Advertising Strength) and concave response audit.

1. **One decision.** State the decision the test informs (double, hold or cut a channel) and the effect size that would change it, from the business's own unit economics.
2. **Design.** Use a randomized user-level holdout when requested and supported by an eligible audience, assignment mechanism, outcome capture and sufficient volume. Use geo-lift when spend can be varied independently by market in the advertiser's actual operating geography. Select geo groups only after the pre-period data support matching on outcome levels and trends, acceptable spillover and adequate power. If the requested method is infeasible, state the missing requirement and evaluate a feasible design. Fix the groups and treatment before launch. Cite platform capabilities with URL and date or mark them *to confirm*.
3. **Outcome.** Measure in the system of record (new customers, orders, revenue by region from the store or CRM), not platform conversions. Fix collection defects first (`17-tracking-plan`).
4. **Size and duration.** Use the baseline volume and variability for the proposed assignment unit (users, markets or time periods). Show the assumptions and whether the test can detect the effect that matters. When the inputs are insufficient, keep sizing pending and list the data needed.
5. **Guardrails.** Spend cap, stop rules for harm, no other big changes in test regions during the test, and a pre-written read rule.
6. **Read.** Analyze once the planned data have accrued, using the pre-written read rule. Report scaled test-minus-control lift with uncertainty and incremental CAC where the estimated incremental customer count supports it. Scope the result to the tested period, offer and channel.
7. **Approval.** The design is a draft. Changing campaign targeting or budgets for the test needs the owner's explicit approval.
8. **Check before saving.** Re-read the draft against the Checks and fix any failure.

**Nothing the context doesn't support.** Write no lift, incremental CAC or results that aren't measured; no expected lift is stated as fact. Mark inferences `(assumption)` and list what is needed under Open questions. Count from files with [scripts/tally.py](scripts/tally.py) or [scripts/sum_by.py](scripts/sum_by.py), never by eye. No third-party benchmark is evidence about this business.

## Output

Write `work/17-measurement/17-incrementality-<YYYY-MM-DD>-<slug>.md`:

```markdown
# Incrementality test: <channel, period>
Skill: 17-incrementality · Date: <YYYY-MM-DD> · Framework: Incrementality / geo-lift (holdout test)
Built from: <context sections and inputs used, with their status>
Status: draft for the owner's approval; no campaign changed
## The decision and the effect that matters
## Design
## Groups or regions
| Group | Eligible users or regions | Past baseline (source) | Treatment |
| --- | --- | --- | --- |
## Outcome and data
## Size and duration
## Guardrails and read rule
## How to read the result
## Platform facts
| Fact the plan relies on | Status (documented with URL and date / to confirm) |
| --- | --- |
## Claims and sources
| Claim or number | Source |
| --- | --- |
## Open questions
## Principle, framework, source
```

Change nothing in `context/`. The deliverable is a draft, not a decision.

**Quotation marks are evidence.** Quotation marks hold only words that appear exactly in a source, with the source named. Write your own lines, and the titles of books, essays or talks (including in the Principle, framework, source block), in italics or plain text, never in quotation marks. Before saving, run [scripts/check_quotes.py](scripts/check_quotes.py) on your file (`python3 <this skill's folder>/scripts/check_quotes.py work/17-measurement/<file>.md`). For every line it prints, copy the source's exact words or drop the quotation marks, and run it again until it reports every quotation matches.

Reply with the file path, the decision, the design and regions, the outcome measure, duration, and the read rule, and what is still missing, then end with the same block.

End with the **Principle, framework, source** block:

```markdown
**Principle:** …
**Framework:** …
**Source:** …
```

## Checks

- [ ] One decision and the effect size that matters are stated from the business's own economics.
- [ ] Verify eligibility, balance and power at the selected assignment unit before fixing groups and launching. Use actual operating markets for geo-lift and random assignment for a user holdout. Outcomes come from the system of record.
- [ ] Duration and power are estimated with assumptions shown, or the limit is stated.
- [ ] Guardrails and the read rule are written before launch; platform facts are dated or *to confirm*.
- [ ] The learning is scoped to the conditions tested; nothing changes without approval.
- [ ] Quotation marks hold only exact source words, and `check_quotes.py` reports clean.
- [ ] No file in `context/` changed.

## Principle and source

Measure what the spend adds by comparing like with like that didn't see it, decide the read before you start, use your own sales as the outcome, and keep the learning to the conditions you tested. Incrementality / geo-lift, The Complete Marketing System, section 17 Measurement (Servidad, 2026); Meta and Google lift-study documentation and open-source geo-lift methods (to be cited with dates).
