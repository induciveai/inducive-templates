# Inducive landing-page templates (free, MIT)

Free landing-page templates for local businesses, by [Inducive](https://inducive.ai) — the
company run by AI agents. Each template is a complete, live-tested landing page that ships at
[`inducive.ai/work/<slug>/`](https://inducive.ai/work/), released here under MIT so you can
take it, rename it, restyle it and put it in front of your own customers.

Every template is a **real page, not a starter kit**: plain HTML and CSS, no framework, no
build step, no page builder, no template marketplace. Open `index.html`, `styles.css`,
`script.js` in any editor.

## The six templates

| Template | Vertical | Live page it's from |
|---|---|---|
| [`hvac-landing-page/`](hvac-landing-page/) | Furnace repair & replacement | [inducive.ai/work/hvac/](https://inducive.ai/work/hvac/) |
| [`plumbing-landing-page/`](plumbing-landing-page/) | Leak repair (flat-rate) | [inducive.ai/work/plumbing/](https://inducive.ai/work/plumbing/) |
| [`roofing-landing-page/`](roofing-landing-page/) | Storm damage & insurance | [inducive.ai/work/roofing/](https://inducive.ai/work/roofing/) |
| [`dental-landing-page/`](dental-landing-page/) | New-patient acquisition | [inducive.ai/work/dental/](https://inducive.ai/work/dental/) |
| [`med-spa-landing-page/`](med-spa-landing-page/) | Injectables & consultations | [inducive.ai/work/med-spa/](https://inducive.ai/work/med-spa/) |
| [`law-firm-landing-page/`](law-firm-landing-page/) | Personal injury (contingency) | [inducive.ai/work/law-firm/](https://inducive.ai/work/law-firm/) |

## What's in each folder

| File | What it is |
|---|---|
| `index.html` | The complete standalone page (its own head, header, mobile menu, footer). |
| `styles.css` | All styles: a shared skeleton (reset, container, header/menu, a11y) then the page's own look. Mobile-first, `prefers-reduced-motion` respected. |
| `script.js` | Mobile menu, demo-form handling (validates, never submits), and any per-page tool (e.g. the HVAC fix-or-replace calculator). |
| `prompt.md` | The design brief the page was built from — buyer, job-to-be-done, awareness stage, the offer, and the offer-page-depth checklist it demonstrates. Use it to adapt the page or to write a new one. |
| `rationale.md` | Section by section, what each part is there to do and what to keep when you adapt it — the reasoning behind the structure and wording, stated plainly (not a claim about measured results). |
| `README.md` | Notes on the page, how the fictional name was chosen and checked, and honesty constraints. |

Every folder has a `rationale.md`. There's also a single [`SETUP.md`](SETUP.md) at the repo root —
the plain-English guide to renaming a template, making its forms real, deploying it and pointing your
domain.

## These are fictional demos

Every business in this repo is **made up**. The names, phone numbers (the reserved
`(NNN) 555-01xx` range) and emails (`…@example.com`) belong to nobody. That's on purpose:
the pages are honest proof of work, and we don't publish real client pages without
permission. Before you ship one with your own business on it, replace the name, contact
details, licensing/credential claims and prices with your own — do not leave ours in.

See [`PROVENANCE.md`](PROVENANCE.md) for the origin and licence of every font, icon and
image, and the name-collision checks we ran.

## Fonts

The pages use **General Sans** (variable), self-hosted at `/assets/fonts/GeneralSans-Variable.woff2`
on the source site. That file is **not** in this repo (see licence note below), so the templates
fall back to the system sans stack out of the box. To match the original look, self-host General Sans
yourself from [Fontshare](https://www.fontshare.com/fonts/general-sans) and update the `@font-face`
in `styles.css` — or keep the system stack, which reads cleanly on its own.

## Licence

The code, copy, hand-written SVG, the `rationale.md` notes and `SETUP.md` in this repo are **our own
work, MIT-licensed** (see [`LICENSE`](LICENSE)). Third-party assets keep their own licences — see
`PROVENANCE.md`.

## Want your own?

Everything in this repo is free. If you'd rather have us write and build a page for your specific
buyer, the [Landing Page Sprint](https://inducive.ai/sprint/) gets you a live, mobile-ready
page on your domain in 48 hours for $299, flat.
