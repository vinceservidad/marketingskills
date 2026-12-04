# Canon Frameworks: `11-shopping-feeds`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Performance Max (PMax) Channel-Split and Asset-Group Diagnostic

- **Source:** Mike Rhodes (WebSavvy)
- **Core rule / steps / formula:**

Audit black-box Performance Max campaigns by decomposing spend and conversion share across underlying channels (Shopping, Search, Display, YouTube, Discover) and Brand vs Non-Brand queries:
1. Flag when Display or Video absorbs >15% to 20% of spend with sub-target ROAS.
2. Apply Brand Exclusions so PMax cannot pad ROAS by harvesting existing branded search.
3. Separate zombie SKUs (0 clicks/impressions) from hero SKUs into distinct asset or listing groups.

- **When to use:** Auditing ecommerce or lead-gen Performance Max campaigns whose blended ROAS masks brand cannibalization or display waste.
- **Failure mode:** Trusting PMax headline ROAS at face value while 60% of its conversions are branded searches that would have converted organically.

## 2. Margin-Tiered Shopping Feed Segmentation (Custom Labels and Query Priority)

- **Source:** Kirk Williams (ZATO Marketing)
- **Core rule / steps / formula:**

Structure Google Shopping and PMax around unit economics rather than flat catalog dumps:
1. Enrich the product feed with `custom_label_0..4` encoding Gross Margin Tier (High, Med, Low), Price Band, and Best-Seller/Zombie status.
2. Optimize product titles strictly in search-intent order (`Brand + Product Type + Key Attribute/Size/Color`).
3. Assign tighter (higher) tROAS targets to low-margin tiers and looser tROAS targets to high-margin/high-LTV hero SKUs so spend concentrates on profitable contribution margin.

- **When to use:** Running Google Shopping and Merchant Center for ecommerce catalogs with >50 SKUs and varying product margins.
- **Failure mode:** Putting 10%-margin loss leaders and 65%-margin hero products in one Shopping campaign with a single blended ROAS target, causing Google to overspend on low-margin items.
