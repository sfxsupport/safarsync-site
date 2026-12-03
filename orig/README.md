# SFX Travel Manager — website

The product website for **SFX Travel Manager** (booking, duty slip, GST billing, khata, driver and fleet software for
travel and taxi operators in India). Plain static HTML + one Tailwind CSS file. It loads nothing from the internet.

Open `index.html` in a browser, or put the folder on any static host.

| Page | What it is |
|---|---|
| `index.html` | Home: hero, product tour, AI assistant, time saved, pricing, getting started, FAQ |
| `demo.html` | Live demo: one whole trip in 7 chapters, real screens |
| `ai.html` | The AI assistant (Claude / ChatGPT connector) |
| `features.html` | Every part of the product, and the nine reports |
| `help/` | Help Centre: 11 step-by-step guides with a screenshot for every click |

All "Book a free demo" buttons go to the demo form on https://travel-manager.sfxsupport.com/welcome#demo.
Screens show the demo company "Shree Khemji Tour And Travels" on a local demo copy (no real customer data).

## Rebuilding

`build/` has the generator. It reads the walkthrough screenshots made on a local demo server and writes this folder;
paths inside `build.mjs` point to the laptop where it was made, so change `SITE`, `GUIDE` and `DL` at the top first.

```
cd build
npm install
node build.mjs
npx tailwindcss -c tailwind.config.js -i input.css -o ../site.css --minify
node check.mjs      # broken images, dead links, script errors (needs Edge + playwright-core)
```

The generator runs `build/seo.mjs` as its final step. That script adds the self-referencing canonical URL, search and social metadata, JSON-LD structured data and `sitemap.xml` for every public page. To refresh only the SEO layer without rebuilding the screenshots or CSS, run:

```
node build/seo.mjs
```
