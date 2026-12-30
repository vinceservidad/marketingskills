---
name: 00-router
description: Diagnose marketing symptoms; route to the owning skill, upstream first. Use for leads but no sales, stalled growth, where to start, what a task needs first, or explaining a framework. Not for tasks.
---
<!-- generated:rules:start -->
Before using this skill, read the bundled [operating rules](_shared/AGENTS.md). Label observed facts, calculations, inferences, assumptions and unknowns separately. Never invent benchmarks, results, margins, customer language or causality. Judge work by the primary business outcome (profit, realized revenue or qualified pipeline), not by ROAS, CTR or platform attribution. Get explicit approval before any live change to budgets, campaigns, tracking, offers or pages. Before any current claim about a platform, apply [PLATFORM-CURRENCY.md](_shared/PLATFORM-CURRENCY.md); use the terms in [GLOSSARY.md](_shared/GLOSSARY.md) and classify knowledge with [KNOWLEDGE-TAXONOMY.md](_shared/KNOWLEDGE-TAXONOMY.md).
<!-- generated:rules:end -->

# Marketing router

Every marketing request belongs to one of eight questions and one of twenty sections. Route to the section that owns the requested deliverable or the decision under diagnosis. Check the evidence for its real prerequisites, then hand off.

## Needs (read before routing)

- Read the user's supplied evidence, relevant project notes in `inputs/` or `work/`, and the frontmatter and `Status:` lines of available `context/` files. A missing file says only that it is absent. Check whether the user or project already established the decision.
- [references/skills.md](references/skills.md): every skill, its section, whether it is built or planned, what it writes and what it requires.
- [references/diagnosis.md](references/diagnosis.md) whenever the user describes a result or symptom rather than a task.
- [references/term-index.md](references/term-index.md) for definitions and teaching. In a build request, use it only to identify a method the deliverable owner can apply.
- [references/sections.md](references/sections.md) for a section's job, principles, frameworks and sources: read only the section you need.
- Nothing is required to route. The router decides what has to happen first; it never refuses for lack of context, and it never fills a gap with invented business facts.

## Process

1. **Classify the request.** Build (wants one artifact), diagnose (reports a result or symptom), plan (where to start, what next, in what order), or learn (wants to understand a topic or framework).
2. **Diagnose symptoms.** Match the symptom to a row in diagnosis.md. Inspect the "check first" sections before the "then" sections using the evidence in the request and project. Route to the first upstream decision that lacks sufficient evidence, is provisional on the point at issue, or conflicts with observed results. Cite the evidence that clears or flags each section. Label inferences and unknowns.
3. **Find the owner.** For a build request, match the requested deliverable to the purposes in skills.md. Carry any named framework, tactic or metric into the brief as a method or constraint. For example, *write a cold paid-search landing page using PAS* goes to `12-landing-page` with PAS as its copy method. Use term-index.md as the starting point for explanation requests about those terms.
4. **Walk the upstream chain.** For each prerequisite in the skill index ("Requires"), check the listed alternatives and see whether an existing decision or sufficient evidence in the request or project answers it. Cite and pass that evidence to the owner. Check the status of commitments such as prices and guarantees and obtain confirmation when required. Add the skill that owns a missing decision only for a genuine gap, then repeat for its prerequisites. For example, content in Current alternatives and Proof stack meets both requirements for `14-sales-enablement`.
   - **Paid-media launch sequence.** Resolve genuine upstream gaps in customer, targeting, awareness, offer, message and allowable acquisition cost. Draft the campaign with its channel owner: `11-paid-social` for social, `11-paid-search` for text search, or `11-shopping-feeds` for Shopping, feed-based Performance Max and Merchant Center. Use `12-landing-page` for destination-page specifications and `17-tracking-plan` for conversion tracking specifications. Drafting is separate from live implementation. Obtain explicit owner approval for live changes, then verify the actual destination, conversion events and attribution identifiers before activating spend. Where an incrementality test is planned, design it with `17-incrementality` and fix the groups, outcome and read rule before launch. Use `17-analytics` and `17-attribution` after traffic arrives and read lift only after the experiment has accumulated the data needed for its planned analysis.
5. **Plan from nothing.** When no relevant upstream decision or evidence is available from the request or project, follow the learning order: Customer → Awareness → Offer → Message → Copywriting → Funnel → Distribution → Measurement. Start with `02-customer-research`. For paid media, use the launch sequence above. List each unknown as an open question.
6. **Teach.** For a learn request, explain the principle and framework from sections.md in the user's terms, show where it sits in the system (question, section, what it depends on), and recommend, in the reply as well as the route file, the skill whose output builds the artifact, by its full name (for example `07-value-ladder`), saying that running it builds the artifact for this business (and whether it is built or planned), because building the artifact is how the skill is learned.
7. **Write the route file** (below), then hand off:
   - Build request: invoke the first skill in the sequence now if it is `built`. If it is `built` but not loaded, name its plugin from skills.md and say enable <plugin>. If it is `planned`, say so plainly; you may do the work with that section's frameworks from sections.md, writing the result to `work/<NN-section>/<skill-name>-<YYYY-MM-DD>.md` (never into a context section another skill owns).
   - Diagnose, plan or learn request: stop after the route. Give the first step and what the user must supply, and offer to start it.

## Output

Write `work/00-router/00-router-<YYYY-MM-DD>.md`, adding `-<slug>` after the date when more than one route is written the same day:

```markdown
# Route: <one-line request>
Type: build | diagnose | plan | learn
Question: Q<n>. <question>   Section: <NN Section>
## Diagnosis            (diagnose only: symptom, sections checked in order, evidence for each, verdict)
## Context status       (required decisions, supporting evidence, draft or confirmed status, and true gaps)
## Sequence             (ordered: skill path, why it is here, built or planned, what it needs)
## Next step            (the first skill and what the user must supply, if anything)
## Principle, framework, source
```

Change nothing in `context/`: the router reads context, it does not decide it. End your reply to the user with the same three-line **Principle, framework, source** block, so the routing decision teaches the system as well as answering the request.

## Checks

- [ ] Every skill in the sequence exists in skills.md; none is invented, and planned skills are labelled planned.
- [ ] Each prerequisite is supported by cited evidence or preceded by the skill that can resolve the gap.
- [ ] For a symptom, the "check first" sections were inspected, with evidence, before any downstream fix was suggested.
- [ ] Ownership is respected: an item is routed to the section that decides it, not a section that uses it.
- [ ] Paid-media routes name the channel owner and distinguish draft specifications, authorized implementation, verified page and tracking readiness, launch, and analysis. Experiment groups are fixed before launch when applicable.
- [ ] No business facts were assumed to fill a gap; gaps are routed, not guessed, and `context/` is unchanged.
- [ ] The route file is written and the reply ends with the principle, framework and source.

## Principle and source

Fix the section that decides the result before the sections that express it: results fail at one of eight questions, and the owning section is checked first. Diagnosis table and ownership rule, The Complete Marketing System (Servidad, 2026); find the constraint before you optimize, Theory of Constraints (Goldratt, The Goal).
