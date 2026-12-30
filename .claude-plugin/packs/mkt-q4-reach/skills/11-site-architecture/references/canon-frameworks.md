# Canon Frameworks: `11-site-architecture`

Operational playbooks from the marketing canon assigned to this skill. Use alongside the existing reference guides in this folder.

## 1. Physical and Virtual SEO Siloing (Topical Authority Architecture)

- **Source:** Bruce Clay
- **Core rule / steps / formula:**

Organize site content into tightly themed topic silos so search engines classify domain expertise unambiguously:
1. **Physical Siloing:** Use clean URL hierarchy (`/topic/subtopic/page`).
2. **Virtual Siloing:** Enforce disciplined internal linking (supporting pages link up to their parent hub and laterally within the same silo; restrict cross-silo links to contextually necessary references rather than site-wide footer clutter).
3. **Depth Floor:** Require at least 4 to 5 high-depth supporting pages per core topic silo.

- **When to use:** Designing new site architecture, restructuring sprawling blogs or ecommerce catalogs, or resolving keyword cannibalization.
- **Failure mode:** Flat, unorganized blog URLs with random cross-linking and tag-page bloat that dilute topical authority and split ranking signals across competing pages.

## 2. International SEO URL Matrix and Site Migration Parity Checklist

- **Source:** Aleyda Solis (Orainti)
- **Core rule / steps / formula:**

1. **International Entry Matrix:** Choose `ccTLD` (highest local trust and budget, splits domain authority) vs `Subfolder` (`/es/`, consolidates domain authority, lowest ops cost, default for most sites) vs `Subdomain` (isolated tech stack only), and enforce bidirectional self-referencing `hreflang` tags matching canonicals.
2. **Migration Parity Gate:** Before any domain, URL, or CMS migration, freeze a 1:1 URL redirect map (301s, zero redirect chains), verify staging parity for titles, canonicals, internal links, schema, and `robots.txt`, and monitor 404s and crawl logs hourly for 14 days post-launch.

- **When to use:** Expanding SEO into new languages or countries, or executing a redesign, replatform, or domain migration.
- **Failure mode:** Launching a site redesign without a 1:1 redirect map or deploying broken/non-reciprocal `hreflang` tags, wiping out 40% to 80% of organic revenue overnight.
