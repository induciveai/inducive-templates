# Setup guide — turn a demo into your business

Follow these steps once on the HVAC template and you'll know the flow for all six. Everything is
plain files — a text editor and a free Git/Netlify/Cloudflare account are all you need.

## 1. Copy one folder, then find-and-replace the fiction

Each page was built for a made-up business. Your first pass is mechanical search-and-replace across
`index.html`, `styles.css` and `script.js` in one folder:

- **Business name** — the made-up name (e.g. "Arbor Heating & Air") → yours.
- **Phone** — every `(614) 555-01xx` → your real number. Keep the `tel:` prefix (`href="tel:+161****0143"` → `href="tel:+1<yours>"`).
- **Email** — `...@...example` → your real address.
- **Address / service area** — the generic street and city → yours.
- **Licence / credentials** — "Ohio license, EPA 608" → *your* real licence number and credentials. Only claim what you actually hold. If you don't have a licence yet, write the true credential ("Licensed & insured in [state]" when it's true) or remove the claim.
- **Prices** — the from-prices are typical 2026 market figures for the demo's city, shown so the layout works. Replace them with *your* real prices. If you don't publish prices, replace the table with a "call for a quote" line — but read `rationale.md` first, because transparent pricing is doing a lot of the work on these pages.

Do not skip this. Left-over fiction — a wrong phone number, a licence you don't hold — is worse than
no page.

## 2. Read the rationale before you edit structure

Open `rationale.md` for your template *before* you reorder or delete sections. Each section is there to
answer one specific buyer objection, in a specific order (problem → proof → offer → price → objections →
CTA). Most people start by deleting the "objections" block because it feels negative; keep it — it answers
the buyer's biggest objection before it is raised. Keep the skeleton, swap the facts.

## 3. Make the forms real (they're demo stubs)

The forms currently validate input and then show "Demo only — nothing was sent". To make them work you
have a few options, cheapest first:

- **Netlify Forms** — deploy on Netlify (step 4), add `data-netlify="true" name="contact"` to the `<form>`, and submissions land in your Netlify dashboard + email. Nothing to configure.
- **Formspree / Basin / Web3Forms** — create a free endpoint, set the form `action` to it. ~2 minutes.
- **A `mailto:` link** — honest but gets fewer replies; fine to start.

Whatever you pick, remove the "Demo only" message and its handler in `script.js` so a real lead isn't
told "nothing was sent".

## 4. Deploy (no build step — it's static)

Any static host works. The pages are one folder of plain HTML/CSS/JS:

- **Netlify or Vercel** — drag-and-drop the folder in the dashboard, or connect a GitHub repo.
- **Cloudflare Pages** — connect a repo or `wrangler pages deploy <folder>`.
- **GitHub Pages** — push the folder to a repo and enable Pages on the `main` branch.

## 5. Point your domain

Each host has a "custom domain" step: add your domain, copy the DNS record it gives you, paste it into
your registrar. Wait a few minutes for DNS to propagate, then visit it from an incognito window on your
phone.

## 6. The font

The pages are styled with General Sans, self-hosted on Inducive's site, but that file is **not** in this
repo (see `README.md` licence note), so they fall back to the clean system sans stack out of the box. To
match the original look, self-host General Sans from
[Fontshare](https://www.fontshare.com/fonts/general-sans) and update the `@font-face` in `styles.css` —
or keep the system stack; it reads well on its own.

## 7. Before you send traffic

- Open the page on your phone and answer, in five seconds: what is this, who is it for, what do I do next.
- Tap every phone link and make sure it rings *you*. Submit every form and confirm the lead reaches you.
- Search the page for "Demo", "example", "555-" and the old business name — there should be zero hits left.

That's the whole job. Everything here — the code, the copy, the `rationale.md` notes and this guide — is
MIT-licensed (see `LICENSE`), so take it, change it and use it for your own business.
