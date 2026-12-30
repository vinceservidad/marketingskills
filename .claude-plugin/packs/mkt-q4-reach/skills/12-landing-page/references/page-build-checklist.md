# Building the page

Use this only when the person asks you to build the page itself (HTML, a site builder or a CMS), from copy and sections they have approved. The copy file decides what the page says; this checklist decides whether people can read and use it. Each check passes or fails: report every failure, and never describe the page as done while one stands.

## Structure

- One H1, carrying the headline; headings in order with no skipped level, so the outline reads as the section list.
- Each call to action is a real link or button whose text names the next step (*Book a call*, not *Submit*), and one action keeps one label everywhere on the page.
- Every form field has a visible label, not only placeholder text. An error says what went wrong and how to fix it, next to the field (WCAG 2.2, 3.3.1 and 3.3.2).

## Type and layout

- Few type sizes, taken from one scale (five to seven across the page is plenty); body text 16px or larger.
- Running text about 45 to 80 characters per line.
- One column on phones, and nothing scrolls sideways at 320px wide (1.4.10 Reflow).
- Spacing from one scale, with related items closer together than unrelated ones.

## Contrast and colour

- Text contrast at least 4.5:1; large text (24px, or 18.66px bold) at least 3:1 (1.4.3). Controls, focus indicators and icons that carry meaning at least 3:1 against what is next to them (1.4.11).
- Colour never carries meaning alone: links inside running text are underlined, and errors are written out (1.4.1).

## Interaction and motion

- Every control works from the keyboard and shows a visible focus indicator (2.4.7), and nothing sticky covers the focused item (2.4.11).
- Targets at least 24 by 24px (2.5.8); primary actions on phones are more comfortable at 44px.
- Motion follows the reduced-motion setting, nothing flashes more than three times a second (2.3.1), and no audio plays on its own.

## Media and speed

- Every image has alt text that says what it shows or does; a decorative image has empty alt text.
- Images are sized for their slot and compressed, with width and height set so the layout does not jump while loading.
- Check loading speed in field data (Search Console's Core Web Vitals report) or, before launch, in Lighthouse. Google's published "good" thresholds are LCP within 2.5 s, INP within 200 ms and CLS within 0.1 at the 75th percentile (first-party: https://web.dev/articles/vitals, checked 2026-12-08).

## Before calling it done

1. Look at the page in a real browser at a phone width (390px) and a desktop width (1280px or wider), and keep the screenshots.
2. Run an automated accessibility check (axe or Lighthouse) and fix every violation. Automated checks find only part of the problems, so also move through the whole page with the keyboard and read it zoomed to 200% (1.4.4).
3. Follow every link, submit the form once, and confirm the conversion event fires (`17-tracking-plan`).
4. List each check above as passed or failed in your reply. Publishing the page is the owner's decision.

## Source

Web Content Accessibility Guidelines (WCAG) 2.2, W3C Recommendation (https://www.w3.org/TR/WCAG22/), success criteria as numbered above.
