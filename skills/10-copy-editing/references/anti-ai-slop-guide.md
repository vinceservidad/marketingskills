# Anti-AI Slop Copywriting Playbook

Operational guide to diagnosing and removing AI-generated slop while avoiding false-positive word bans. Use alongside `references/editing.md` and `references/canon-frameworks.md`.

## 1. Defining Slop and Indifference to Truth

- **Sources:** Simon Willison ("Slop is the new name for unwanted AI-generated content", May 8, 2024); *Scientific American*; Merriam-Webster 2025 Word of the Year ("slop"); Harry Frankfurt, *On Bullshit*.
- **Core rule:** Slop is low-effort, unrequested synthetic prose produced without care for the reader's time or for factual truth. Frankfurt distinguishes lying (knowing the truth and hiding it) from bullshit (complete indifference to whether a claim is true or false). AI-generated marketing copy defaults to bullshit whenever it invents statistics, smooths over caveats, or pads empty claims with confident syntax.
- **Operational gate:** Every factual claim, number, quote, or customer result must trace to a verified source in `context/` or `inputs/`. If a claim has no source, delete it or mark the gap explicitly.

## 2. Structural Tells Over Isolated Words (WikiProject AI Cleanup)

- **Sources:** Wikipedia WikiProject AI Cleanup, "Signs of AI writing" (`https://www.wikipedia.org/wiki/Wikipedia:WPAIC`); Ilyas Lebleu interviews (NPR, IEEE Spectrum, TechCrunch, November 20, 2025).
- **Core rule:** Structural patterns are far stronger signals of synthetic slop than any single vocabulary word. Audit drafts for five clustered structural tells:
  1. **Promotional inflation:** Unsourced superlatives and puffery ("stands as a testament", "rich tapestry", "plays a pivotal role") replacing concrete facts.
  2. **Vague attribution:** Weasel phrasing ("experts agree", "industry leaders note", "research suggests") with no named person, study, or date.
  3. **Repetitive cadence:** Consecutive paragraphs with identical sentence counts, identical opening rhythms, or monotonous clause lengths.
  4. **Symmetrical trichotomy (rule-of-three padding):** Reflexively grouping adjectives, nouns, or bullet points into threes even when the evidence supports two or four.
  5. **Fake signposting and hollow transitions:** Throat-clearing openers ("In today's fast-paced digital landscape"), trailing participle clauses ("underscoring the importance of..."), and robotic summary closures ("In conclusion", "Overall").
- **When to use:** Second-pass editing on any AI-assisted draft, landing page, email, or thought-leadership piece before publication.
- **Failure mode:** Doing a surface find-and-replace on a few buzzwords while leaving the inflated structure, unsourced claims, and robotic cadence intact.

## 3. Conversational Writing and the False-Positive Guardrail

- **Sources:** Paul Graham, "Write Like You Talk" (October 2015); WikiProject AI Cleanup false-positive guidance.
- **Core rule:**
  1. **Spoken-voice rewrite (Paul Graham):** Read every sentence aloud. If you would never say that sentence to a smart colleague across a table, rewrite it in plain spoken rhythm. Cut ornamental clauses before polishing individual words.
  2. **False-positive guardrail:** Never accuse a human writer of AI authorship or reject a draft based on a single vocabulary word. Isolated formal verbs (including words that are ordinary in Nigerian English or regional academic registers) are weak evidence on their own. Require a cluster of structural tells (unsourced inflation + vague attribution + repetitive cadence + fake signposting) before flagging a text as synthetic slop.
- **When to use:** Reviewing guest posts, international team drafts, founder thought leadership, and copy submitted by external writers.
- **Failure mode:** Running crude single-word blacklists that flag authentic international English writers while letting smoothly phrased, hallucinated slop pass review.

## 4. Classical Plain-Writing Roots

- **Sources:** George Orwell ("Politics and the English Language", 1946); William Strunk Jr. and E.B. White (*The Elements of Style*); Rudolf Flesch (*The Art of Plain Talk*); Robert Gunning (*The Technique of Clear Writing*); William Zinsser (*On Writing Well*); Claude Hopkins (*Scientific Advertising*); David Ogilvy (*Ogilvy on Advertising*).
- **Core rule:** Anti-slop editing is an extension of 80 years of plain-English discipline:
  1. **Omit needless words (Strunk & White, Zinsser):** Cut qualifiers, throat-clearing intros, and dead phrases that carry zero meaning.
  2. **Prefer active, concrete Saxon verbs over abstract Latinate nouns (Orwell, Flesch, Gunning):** Replace bloated nominalizations with short, direct verbs.
  3. **Anchor every claim in specific proof (Hopkins, Ogilvy):** Specific facts and real numbers persuade; generalities and puffery signal laziness or indifference to truth.
- **When to use:** Establishing house copy standards and training writers or editors on why anti-slop rules exist.
- **Failure mode:** Treating plain writing as a rigid grammar quiz rather than a clarity and honesty discipline tied to the reader's decision.
