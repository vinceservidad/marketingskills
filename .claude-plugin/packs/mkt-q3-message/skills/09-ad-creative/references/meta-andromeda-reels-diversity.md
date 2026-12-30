# Meta Andromeda, Creative Diversity, Reels Essentials and Advantage+ Creative Guardrails

Use when designing Meta ad concept sets, auditing stagnant or repetitive ad accounts, scripting vertical Reels ads, or reviewing Advantage+ Creative enhancements. Treat retrieval, similarity, and Reels specs as platform mechanics to confirm against current Meta documentation and account previews.

## 1. Meta Andromeda and creative diversity blueprint

Modern retrieval-led ad delivery groups near-identical creative (color swaps, caption tweaks, first-word edits) together instead of treating them as separate bets. Give the system genuinely distinct concepts across five dimensions:

| Dimension | What changes between concepts | Why it matters |
| --- | --- | --- |
| Persona | Who the ad speaks to (e.g., busy parent vs. specialty hobbyist) | Unlocks non-overlapping buyer pockets |
| Desire or pain | Core job, fear, or enemy (`09-angle-matrix`) | Different buyers act on different triggers |
| Awareness stage | Unaware story vs. problem agitation vs. solution demo vs. offer | Prevents mismatching cold vs. warm traffic |
| Creative mechanic | Demo, contrast, reframe, third-party witness, founder reveal, proof stack | Avoids visual and structural similarity |
| Format and fidelity | Static card, carousel, lo-fi creator UGC, high-contrast studio demo | Feeds distinct placement inventories cleanly |

Resizing `4:5` to `9:16` or changing background hex values is an adaptation, never a new concept.

**Entity ID collapse:** Under Andromeda retrieval (first-party: https://engineering.fb.com/2026/10/28/ml-applications/meta-andromeda-next-gen-ads-retrieval-gpu-co-design/, checked 2026-12-06), near-identical layouts or opening frames collapse under one **Entity ID**, suppressing extra reach. Change at least two dimensions (persona, mechanic, opening 3s scene, or format).

## 2. Creative similarity vs. creative fatigue triage

Separate three distinct delivery failures before throwing out a campaign:
- **Creative similarity / limited variety:** Ads inside the same ad set share the same visual structure, angle, and opening hook, fighting over one narrow pocket of buyers. Fix by introducing new angles, mechanics, or formats (`09-angle-matrix`, `09-ad-creative`).
- **Creative fatigue:** Frequency rises on a previously winning concept while CTR and cost per business outcome worsen at stable targeting and budget. Fix by producing fresh executions around the winning angle or testing a fresh hook (`09-hooks`). Frequency alone never proves fatigue; rule out seasonality, offer changes, or tracking defects first.
- **Audience saturation or margin cap:** Rising CPM and falling marginal new customers occur across fresh concepts too. Hand budget, placement, or geo expansion decisions to `19-scale-paid`.

## 3. Meta Reels creative essentials (*to confirm* against current Meta Ads Guide)

1. Build native `9:16` vertical first rather than letterboxing horizontal spots, keeping critical visuals, captions, and offers inside current Reels/Stories safe zones (`11-paid-social` checks Ads Manager preview).
2. Win the first 3 seconds simultaneously with **seen** (visual movement or contrast), **said** (spoken hook), and **on-screen text** so sound-off and sound-on viewers catch the premise immediately (`09-hooks`).
3. Maintain visual momentum with purposeful cuts, overlays, or step-by-step beats tied to proof, avoiding slow logo bumpers or static talking heads without visual progression.
4. Test lo-fi organic creator delivery against studio product demonstrations as competing hypotheses rather than assuming one always outperforms (`09-ugc-brief`).
5. End with an explicit spoken, visual, and on-screen call to action matching the exact destination and terms in `context/offer.md`.

## 4. Advantage+ Creative enhancements guardrails (*to confirm* in Ads Manager)

Inspect every automated creative toggle individually at the ad level rather than accepting account defaults blindly:
- **Safe to evaluate per concept:** Minor brightness/contrast adjustments or standard audio-track additions where brand mood fits, verified in placement previews before launch.
- **Keep off unless explicitly approved and checked:** Dynamic text overlays, automated music over voiceover, image expansion that invents background context, or catalog cropping that cuts off product count, ingredients, price, guarantee text, or legal disclaimers.
- **Invariant rule:** Never allow platform AI or enhancement toggles to alter product construction, label text, claims, prices, or compliance disclosures.

## 5. Flexible Ad Format, Threads and Ad Library clustering

- **Flexible Ad Format:** Up to 10 images/videos + text dynamically served as single image, video, or carousel (first-party: https://developers.facebook.com/documentation/ads-commerce/marketing-api/flexible-ad-format, checked 2026-12-06). Group only one concept, awareness level, and URL per ad because asset splits stay opaque.
- **Threads placement:** Conversational copy with clean square/vertical visuals or short video; confirm inventory filters and Partnership Ads limits (first-party: https://developers.facebook.com/blog/post/2025/05/19/introducing-ads-in-threads/, checked 2026-12-06).
- **Meta Ad Library clustering:** Sort active ads by start date as a durability cue only, never fabricating spend/ROAS (first-party: https://www.facebook.com/ads/library, checked 2026-12-06); cluster by angle, 3s hook, format, and offer to find evidenced white space (`context/customer.md`).

## Sources

Meta Blueprint Creative Strategy Professional study guide (July 2026) and Media Buying study guide (February 2026); Meta Andromeda creative diversification principles (verify current Ads Manager controls and Ads Guide specs).
