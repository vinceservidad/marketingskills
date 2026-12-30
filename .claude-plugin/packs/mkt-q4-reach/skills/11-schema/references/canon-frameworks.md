# Canon Frameworks: `11-schema`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Entity-Attribute and Semantic Co-Occurrence Optimization

- **Source:** Bill Slawski (SEO by the Sea)
- **Core rule / steps / formula:**

Optimize pages for entity-based search engines rather than raw keyword repetition:
1. Identify the primary entity (person, product, concept, organization) and its Knowledge Graph or Wikidata ID.
2. Map the expected attributes and co-occurring entities that top-ranking sources establish around it.
3. Express those entity relationships explicitly in both visible copy and JSON-LD schema (`about`, `mentions`, `sameAs`, `hasOfferCatalog`).
4. Eliminate ambiguous pronouns in key definitions so NLP parsers extract clean Subject-Predicate-Object triples.

- **When to use:** Structuring pillar pages, product and brand About pages, schema markup, and GEO/AI-search citation optimization.
- **Failure mode:** Stuffing exact-match keyword variants while omitting core entity attributes and schema disambiguation, causing poor AI and semantic visibility.
