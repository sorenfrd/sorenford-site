# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

People deciding whether to work with Soren. Inferred, not yet confirmed by Soren: hiring managers for a full-time web operations or web lead role and freelance clients who need a site built, rescued or looked after, weighted equally. They arrive from a resume, LinkedIn or a referral, skim on a laptop or phone, and want proof of the work before they write.

## Product Purpose

sorenford.com is Soren Ford's portfolio. It says what Soren does (design, build, planning, operations, product, automation), proves it, and ends in a contact form. Success is a visitor who writes to Soren, or who leaves able to describe one thing Soren built.

## Positioning

A web operations lead who builds by hand and hands over: the site itself is hand-built (WebGL lights, three restyling looks, working demos), and the case studies show shipped products with their decisions written down.

## Operating Context

A static single page plus a 404, three case study pages under /work/, and essays under /writing/. Source in `src/`; `src/build.py` generates the deployed files. Vercel deploys the default branch. Soren reviews changes as draft pull requests.

## Capabilities and Constraints

- Hard rules live in `HANDOFF.md` (no em dashes, typeset apostrophes, never invent numbers, no scrims or holes in the particles, two pinned headlines, minifier limits on source syntax, verification matrix).
- EOS work never appears: not EOS Content Insights, not the Wally redesign, not Organizational Checkup. Content Insights is shown only as the unbranded product with its fictional demo client, Fieldline.
- The project repositories are private, so case studies link to live demos only, never to GitHub repositories.
- Decided 2026-10-11: Strata Site Audit is public, with no pre-launch or testing wording anywhere on the site (Soren, twice). Undecided: how Content Insights' origin is framed (default: "a product I built").

## Brand Commitments

- Name: Soren Ford. Voice: plain, first person, warm, specific; sentence case; no em dashes.
- The aurora, the particle shapes and the three looks (Expressive, Editorial, Engineered) are the identity.
- Pinned headlines: "I build it by hand, and I build it to be handed over." and "Things break at 4:52 on a Friday. I plan for that."

## Evidence on Hand

- Eventide: live demo at https://eventide-amber.vercel.app, README and `docs/PROCESS.md`, screenshots including dark mode and a 31-room stress test, a walkthrough recording.
- Content Insights: runs locally with the Fieldline demo data; screen recordings and dark-mode captures in `/mnt/project-files/portfolio-assets`.
- Strata Site Audit: live WordPress plugin, version 1.1.0, free edition submitted to WordPress.org and Pro sold through Freemius at stratasiteaudit.com; product-site screenshots; test counts from its handoff (unit 599, integration 2637, browser 163 at the 2026-10-13 gate); weekly compatibility check on GitHub Actions.
- No testimonials, client logos or traffic numbers exist. Do not invent them.

## Product Principles

- Show the work doing its job before describing it.
- Every claim is checkable against a repo, a demo or a document.
- The site's own craft is evidence, so new pages belong to the same world rather than a template.
- Reading comes first on case study pages; the lights step back.

## Accessibility & Inclusion

Respect reduced motion everywhere (no autoplay, no particle travel), keep body text at AA contrast in all three looks, and keep every page usable at 320px wide without sideways scroll.
