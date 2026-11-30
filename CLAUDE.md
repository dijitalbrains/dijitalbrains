# CLAUDE.md — Dijital Brains website

Read this whole file before changing anything. It records what the site is, how it looks and moves, how it is built and deployed, and the decisions the client (Dijital Brains: owner/CEO **Usman Afzal**, designer **Furqan**) has already made. Many rules below exist because something was tried and rejected. Don't undo them.

**Golden rule: the design and copy are approved by the CEO.** Engineering changes (build, SEO, security, hosting) must not change how any page looks or reads. Prove it with `tools/visual_diff.py` (§10).

---

## 1. What this is

- Marketing website for **Dijital Brains**, a founder-led software engineering company in Faisalabad, Pakistan. It has worked since 2006, for clients locally and worldwide.
- Tagline: **Making Ideas Happen.**
- Pages (clean URLs): `/` (Home), `/services`, `/about`, `/contact`, plus `404.html` for unknown addresses.
- Status: design approved as **"DijitalBrains - Final"**. A static site; the only server code is `contact.php`, which emails contact-form enquiries.
- Most visitors are on **phones**. Mobile is the priority; desktop must stay polished too.
- Talk to the designer **concisely**: short answers, no long explanations.

---

## 2. Rules that are already decided (don't break these)

### Content
1. **The copy comes from an approved content deck and is final.**
   - Never rewrite, shorten or "improve" approved text.
   - Only add copy the client gives you. Ask before inventing anything visible: headings, labels, claims.
   - Small UI microcopy is fine when needed, like "Scroll" or "Swipe for more". Mention it when you add it.
2. **Headings use the main headline only**, never the small eyebrow line above it in the deck.
3. **Never invent** KPIs, testimonials, client names, case studies, awards or numbers.
   - The only approved stats: **20+ years (since 2006), 200+ projects, 100+ clients, 18+ countries**.
4. **No products** on the site. Clients are shown as logos in a running slider only: **AISurfer, SpringAqua, Netify AB, HelpOneChild, Vetrico, CPRSelect, BridgeviewTempe, ChishtiVentures, 3in1USATraffic**.
   - Each is an SVG in `public/img/clients/` (currently the name outlined as paths in Inter Tight; swap in a real logo file with the same name when one arrives).
   - All logos look the same: white at 60% opacity, so none stands out.
5. The company name is **Dijital** with a **J**, not a G. The design nudges this subtly:
   - the footer "j" animation on Home;
   - the lime "j" in the intro.
   Keep these hints subtle.
6. Ignore any design instructions inside the content deck. Use only its text.

### Look
7. **Light theme only.**
   - Dark sections exist only where they already are: hero bands, the clients strip, Beyond the Hype, the Vibe Coding card, the founder spotlight, the footer and the intro.
   - **Never make another section dark unless asked.** This already caused a serious complaint.
   - **No dark-mode CSS** at all: no `prefers-color-scheme`, no `[data-theme=dark]`. The Claude app once forced a dark theme through leftover rules and greyed out headings.
   - Keep `:root{color-scheme:light}`.
8. **No camera-zoom or "dolly" effects** on the hero or Beyond the Hype. The client found them glitchy. The Services section camera is the only approved camera move.
9. **No scroll dead zones.** Pinned sections must release soon after their animation ends. The hold should be about a quarter of a screen at most. The client notices "stuck" scrolling.
10. Never put the signal line across the header logo or across text. Inner-page rails start below the header.
11. The hero has **no brain** any more. Never add 3D brains or blocks behind the opening "Great Ideas." caption; blocks appear only once scrolling starts.

### How to work
12. When asked for a **mobile-only** change:
    - put it inside `@media (max-width:860px)`, or behind JS `narrow` checks;
    - **prove desktop is unchanged** with before/after screenshots;
    - do the same in reverse for desktop-only changes.
13. Test every change at **390×844** and **411×760** with enlarged text (Android font scaling, `--zoom 1.15`), and at **1440×900** (also 1100×800).
14. Use the existing components, tokens and motion language below. A new page must look like part of the same site.
15. No privacy policy link until the client supplies a page. The 404 page is not linked anywhere.

---

## 3. Design thinking — the concept

**The signal.** One glowing signal travels through the whole site, the way an idea travels through a team and becomes software. It borrows from the logo and the office wall graphics:

- **Logo:** an inverted triangle split down the middle. The **left half is green** and the **right half is blue**, with circuit lines inside. The left half stands for the idea and the client; the right half for engineering, "us". Together they make one mark.
- **Circuit language:** lines run vertical or horizontal with **45° chamfered bends**, ending in **ring pads** (hollow circles). Use this style for every connector.
- **Spark:** a small white dot with a lime ring and glow. It is the signal head and the "idea".
- **Story arc of the homepage:**
  1. **Hero:** an idea (spark). Green blocks (your idea) and blue blocks (our engineering) are **built together** into one structure, and the idea on top lights up.
  2. **Clients:** trust strip with stats and a slider.
  3. **Services:** the signal draws circuit lines to each of the 5 service cards. A camera follows it, then pulls back to show the whole network. On mobile it's a vertical zigzag.
  4. **Beyond the Hype (AI):** the signal runs down through 4 isometric layers. Each layer draws its own capability.
  5. **Experience You Can Build On:** one core (the logo tile) powers laptop, phone and ERP. These are the 3 reasons, shown as tabs and a card on mobile.
  6. **About teaser (Engineering Ideas Into Reality Since 2006):** a growth line from 2006 to Today.
  7. **Final CTA (Let's Make It Happen):** the signal ends in a spark. In the footer it travels on to the "j" of the giant wordmark.
- **Inner pages:** the signal becomes a **rail**.
  - A vertical line runs down the left side of each page.
  - It lights a ring pad at every section heading and branches into cards and photos.
  - It ends in the blue closing band's spark.
  - Each page hero has one brand drawing:
    - Services: a circuit chip;
    - About: a growth line;
    - Contact: a globe with arcs;
    - 404: an interactive particle "404".
- **Tone:** calm product-engineering confidence. Lots of white, crisp type, the brand colours used as light (glows and gradients) rather than big fills.

---

## 4. Design system

### Colour tokens (`:root` in `src/css/site.css` (inner pages) and `src/css/home.css` (homepage))
| Token | Value | Use |
|---|---|---|
| `--bg` | `#FFFFFF` | page background (light sections) |
| `--bg2` | `#F4F7FA` | pale alternate sections (`.sec.alt`), illustration backgrounds |
| `--ink` | `#0A1626` | text on light |
| `--mute` | `#5A6A7D` | body/lead text on light |
| `--line` / `--line2` | `rgba(10,22,38,.09)` / `.17` | hairlines, card borders |
| `--night` | `#050B14` | dark sections, footer, intro |
| dark card | `#0B1625` | cards/tiles on dark |
| text on dark | `#EEF3F8`; muted `#93A3B8` / `#8C9CB1` / `#6F8097` | |
| `--green` | `#68A042` | primary brand green, `.dot` heading periods, button arrow circle |
| `--lime` | `#B4CC30` | spark, highlights, "j", success |
| `--blue` | `#1E86C4` | brand blue |
| `--cyan` | `#26A9DC` | signal head, focus ring, links on dark |
| error | `#E2574C` | form errors, "signal lost" |

- **Signal gradient**, top to bottom or left to right: `#B4CC30 → #68A042 → #26A9DC → #1E86C4`. The rail uses `#26A9DC → #68A042 → #B4CC30 → #26A9DC → #B4CC30`.
- **Closing band (`.cta`):** `linear-gradient(135deg,#0A3A66,#1468A8 55%,#1E86C4)` with a lime radial glow in the top right.
- **Glows** are radial gradients or box-shadows, never animated `filter: blur()` (see Performance).

### Type
- **Display:** **Inter Tight** 600 (also 500 and 700), letter-spacing −0.035 to −0.055em, line-height about 1.0, `text-wrap: balance`.
- **Text:** **Inter** 400/500/600, 16px/1.6.
- Both are self-hosted (`public/assets/fonts/`, `src/css/fonts.css`: copies of the Google Fonts files, latin subsets). No request goes to Google.
- Headings end with a coloured period: `<i class="dot">.</i>` (green; lime on some dark bands).

| Role | Mobile | Desktop (≥861px) |
|---|---|---|
| Page H1 `.t1` | `clamp(40px,11.2vw,58px)` | `clamp(56px,6.2vw,104px)` |
| Section H2 `.h2` (inner pages) | `clamp(32px,8.6vw,44px)` | `clamp(44px,4.9vw,80px)` |
| Homepage H2 | `clamp(40px,min(5.6vw,9.2vh),94px)` | |
| Homepage hero H1 | `clamp(48px,min(6.1vw,11.6vh),112px)` | |
| CTA H2 | `clamp(40px,11vw,60px)` | `clamp(60px,7.6vw,128px)` |
| Lead `.lead` | 16.5px | `clamp(17px,1.35vw,20px)` |
| Body `.body p` | 16.5px/1.7, max 62ch | |
| Labels / eyebrows in UI | 12–13px, 600, uppercase, +0.08em | |
| Footer bottom line | 11.5px | |

### Layout
- **Breakpoints:** mobile first.
  - `861px` and up is desktop: two-column sections, nav links visible, no drawer.
  - `≤420px` hides the wordmark in the nav and makes the footer one column.
- **Container `.cont`:** max-width 1240px.
  - Padding `0 20px 0 48px` on mobile (leaves room for the rail at x=22).
  - `0 48px 0 112px` on desktop (rail at x=44 inside the gutter).
- **Section padding `.sec`:** 84px on mobile, 140px on desktop.
- **Page hero `.phero`:** dark, `124px 0 72px` on mobile; on desktop 180/120, `min-height: 88svh`, two columns with copy and a brand drawing.
- Use `svh` for viewport heights on pages, and `overflow-x: clip` on body.

### Components (reuse these)
- **Button `.btn`:** a pill with min-height 52 and an arrow in a 38px green circle, `{ARW}` in Python. The arrow rotates −45° on hover.
  - Default is dark ink on light; `.btn.lt` is white on dark.
  - The secondary homepage button is an outline pill.
- **Nav:**
  - Fixed. Transparent at the top; `.solid` at 96% opacity once scrolled (no backdrop blur); `.ondk` over `[data-dark]` sections.
  - Hides on scroll down and shows on scroll up.
  - Desktop has links in the centre and a "Let's Talk" pill.
  - Mobile has a round menu button that opens a full-screen white drawer with large links.
- **Reveal:** add `.rv` to any block. It fades up 26px when it enters the viewport (IntersectionObserver adds `.in`).
- **Cards:**
  - white, 1px `--line` border, radius 18–22px;
  - soft shadow `0 30px 60px -28px rgba(10,30,60,.25)`;
  - lit state uses the card's own `--c` colour on the border and shadow.
- **Illustration tiles:** radius 14–22, `#F4F7FA` background with a 20–24px dot grid (`rgba(10,40,80,.09–.13)`).
- **Photos:** `pic(src, alt, cls, object-position)` in `src/pages/about.py` makes a `figure.pic` with radius 22. Use `.wide` (16:10) or `.tall` (4:5). Images go in `public/img/` (the build adds their width/height).
- **Photo placeholder:** `ph(title, note)` draws a striped box with a camera icon. Only use it when the client says a photo will come later.
- **Chips:** pill labels with a white background and a `#DCE3EA` border (for example 2006 / Today, or the 404 status chip).
- **Closing band `.cta`:**
  - every inner page ends with the blue band, a headline, a lead, a white `.btn.lt`;
  - it also holds the end spark `<span class="spk2" data-end>` (the rail ends here and the spark lights).
- **Footer** (same on every page; `footer()` in `src/layout.py`, the homepage uses `footer(home=True)`):
  - logo + "Making Ideas Happen." + one-line description;
  - **Member of: PSEB (first), FITCO (second)** on white tiles. The PSEB tile opens a popup (`dialog#certd`) showing the PSEB certificate image (`img/pseb-certificate-2026.jpg`) (no PDF button; `docs/PSEB-Company-Certificate-2026.pdf` is only a fallback for browsers without `<dialog>`). The FITCO tile links to https://fitco.pk/employer-listing/dijital-brains/ in a new tab;
  - Services (5 links to `/services#svc-1..5`), Company, Connect;
  - Connect holds email, phone, address and round Facebook/LinkedIn buttons;
  - giant faded "Dijital Brains" wordmark;
  - small © line (year set by JS).
  - On desktop the columns are `minmax(0,1fr) repeat(3,max-content)` with equal gaps.

### Brand assets
- `public/assets/brand/mark.png` (triangle logo, 207×160, transparent).
- `public/assets/brand/word.png` (wordmark, 593 wide). The J of "DIJITAL" sits at 12.6%–17.4% of its width.
- `pseb.png`, `fitco.png` (member logos).
- They are served as files from `/assets/brand/` (never inline them as base64: that made every page 200–400 KB). Photos are files in `public/img/` (`ceo.jpg`, `event1-3.jpg`, `office.jpg`, `culture-*.jpg`).
- `tools/make_icons.py` makes the favicon set and the share image (`public/og-image.png`) from these files; rerun it if the logo changes.
- Never edit or recolour the logo. To show it on dark, use a glow or a light tile.

---

## 5. Animation language

### Principles
- **Scroll is the timeline.**
  - Homepage sections are pinned scenes (a sticky `.stage` inside a tall `section.scene`), driven by progress `p` from 0 to 1.
  - Inner pages use the reading-line rail and reveals.
- **Easing:** `--ease: cubic-bezier(.19,1,.22,1)` for UI. Use ease-out or back-out for things that land, and linear for flowing dashes.
- **Durations:** UI 0.2–0.6s; reveals 1–1.2s; draw-ons 0.8–2.3s; ambient loops 1–4s.
- **Ambient loops are quiet and slow**: dashed-line flow (`stroke-dashoffset`), soft pings (scale and fade rings), gentle blink and breathing.
  - They run only while their element is lit or in view (`animation-play-state` toggled by `.on` / `.in`).
- **Everything respects `prefers-reduced-motion`:** static final states, no loops, no intro.
- Lines draw with `pathLength="1"` plus `stroke-dasharray:1; stroke-dashoffset:1→0`, or measured lengths.
- Glow: a thick, low-opacity copy of the stroke behind the main stroke (`.gl` / `.gw`).
- Motion that must stay crisp: never leave `will-change: transform` on text layers after they stop moving (it causes blur).

### Homepage (`src/pages/home.html` markup, `src/js/home.js` scenes, `src/js/hero.js` canvas)

| Scene | Height (vh) | What happens |
|---|---|---|
| **Intro** (overlay `#intro`, about 3.7s, fixed timing, not load-based) | — | Dark. A spark drops in, then splits: green traces the left half of the logo triangle and blue the right; circuits and pads draw; the real logo fades in with a glow; the wordmark sweeps in; the "j" lights lime with a tiny hop; "Making Ideas Happen." appears; a 000–100 counter and bar run; a glowing seam runs down the centre and the screen opens like two doors. Plays **only on first visit or refresh**: inner pages leave a `sessionStorage` / `window.name` note `dbnav` on link click, which the homepage reads to skip. Tap skips. Scroll is locked while it plays. |
| **Hero** `#hero` | 200 | "Great Ideas." caption and spark, then the signal line travels to the visual. Canvas `#brain` (2D): blocks fly in and lock into a 3×3 / 2×2 / 1 stepped pyramid as the user scrolls (`DBH.asm` 0→1): green from the left, blue from the right, centre column two-tone. The top **idea** block lights lime with a sparkle (`DBH.fire`); floor traces and pads appear and signal packets keep arriving from both sides. Then `#hcopy` shows the H1 "Great Ideas. Built Together." and CTAs. |
| **Clients** `#clients` | auto | Stats `#stats` and slider `#mq`: client logo, our mark, client logo, our mark at equal spacing (`margin-right` on each item, never flex `gap`, so the −50% loop stays seamless). The list is the `CL` array in `src/js/home.js`; the set is rendered twice and slides 50% in 90s (70s on mobile). |
| **Services** `#services` | 560 | Camera module (`CIR`, `#world` transform): zoom into card 1, follow the signal card to card (each card holds about 6% of the scroll), then pull back to the overview. `LAY` holds the wide (1700×1050) and narrow (760×1400 zigzag) layouts. `fitCards()` auto-fits card text on mobile, using CSS vars `--hf`, `--pf`, `--ho`. The world gets `will-change` only while moving. |
| **AI** `#ai` | 300 | 4 isometric plates (`#stack`). The signal runs down and each plate lights in turn. Each plate's drawing (`ICON[i]`) is drawn flat in −100..100 plate space and projected with `matrix(w/200,h/200,-w/200,h/200,cx,y)`. Use `vector-effect="non-scaling-stroke"`, and keep drawings out of the front corner, which the next plate hides. |
| **Why** `#why` | 290 | Core logo tile powers laptop, phone and ERP; 3 numbered cards light in turn. Mobile: tabs (01 02 03) plus one card (`li{display:contents}` grid), and a container-query tree diagram (`--u:min(1cqw,1.6cqh)`). |
| **About** `#about` | 300 | Growth line 2006 → Today with milestone chips, plus the office photo (desktop). Mobile: the chart is positioned under the text by JS. |
| **CTA** `#contact` | auto | Blue band; the signal ends in a spark. |
| **Footer** | — | Homepage only: a time-based animation `FT` (states 0–4). The signal runs from the CTA spark through a column gap to the "j", lights it, sweeps the letters, then fades and retracts. It resets when the footer leaves view, and its route goes around the member logos. |

- **Chapter gauge** (`#gauge`, bottom left) shows progress bars and, on desktop, the current section name from `data-ch`.
- **Scene engine:** `Scene(section, geo, upd)`.
  - `geo({W,H,sx,yr,rel,narrow})` returns `{strokes:[{d,a,b,main}], E, mode, ...}`. Each stroke draws between progress `a` and `b`, measured with `rel(el)` (`{l,t,r,b,cx,cy,w,h}` relative to the stage).
  - `upd(p, S)` updates the state of the section.
  - Scenes rebuild on resize. Height-only resizes from a mobile address bar are ignored.
  - Progress uses the stage's own height (`S.H`), not `innerHeight`.
- **Dead-zone rule:** a scene's last change should happen at about p≈0.86–0.94, or have only a short hold. If you lengthen an animation, lengthen the section height proportionally, and the other way round.

### Inner pages
- **Rail** (`src/js/site.js`):
  - starts below the header;
  - draws to a reading line at 62% of the viewport;
  - lights pads, adds `.lit` to the heading, and `.on` to the target.
  - Markup API:
    - `data-node` on a heading puts a pad on the rail at its first line (`data-node="mid"` puts it at the element's vertical middle);
    - `data-c="#hex"` sets the pad colour;
    - `data-to="#id"` draws a branch into that element (a horizontal line at its top when it is below);
    - `data-mob` makes the node mobile-only;
    - exactly one `[data-end]` (the `.spk2` in the closing band) ends the rail.
- **Services cards:** each has an SVG illustration with a quiet loop (flow lines, pings, blinking, progress), running only when the card is `.on`.
- **About "Our Story":**
  - an animated SVG signal: 2006 code → collaboration → worldwide → AI today;
  - tiles pop as the line reaches them;
  - then a pulse loops along the path.
- **Contact:** a globe hero (arcs bulge from the globe centre) and a form with validation. The success panel is clearly labelled a preview.
- **404:** canvas particles form "404".
  - Scroll pulls them home from left to right.
  - The pointer or a finger repels them and probes nearby points.
  - A click or tap sends a pulse.
  - Once restored, packets run along the traces; the chip reads "Signal lost" then "Signal restored".

---

## 6. Tech stack

- **Plain HTML, CSS and JavaScript**, served as static files. No framework, no bundler, no npm.
  - CSS and JS are real files in `src/css` and `src/js`, loaded as `/assets/...?v=<content hash>` (cached for a year, refreshed by every change).
  - Images, logos and documents are files (`public/`).
- **Python 3 build** (`build.py`, standard library only) renders the pages from `src/` into `dist/`.
- **SVG** for all drawings, lines and illustrations. **Canvas 2D** for the hero blocks and the 404 particles.
- **Lenis 1.1.13** for smooth wheel scrolling, self-hosted (`public/assets/vendor/`). On for fine pointers only; touch scrolling stays native.
- **Fonts:** Inter Tight, Inter (and JetBrains Mono on the homepage), self-hosted.
- **No third-party requests at all** (no CDN, no Google): the Content Security Policy only allows the site's own files.
- **Server:** Apache 2.4 on cPanel shared hosting with PHP. `public/.htaccess` (clean URLs, redirects, security headers, caching) and `public/contact.php` (contact form → PHP `mail()`).
- No three.js any more (the brain was removed).
- **Testing:** Playwright and Chromium, PHP, Apache (see §10). Dev-only; nothing is installed on the server.

---

## 7. Project structure and workflow

```
build.py            builds dist/ from src/ + public/ (python3 build.py)
src/
  layout.py         ONE place for site facts and shared markup: contact details, NAV, SERVICES, member logos,
                    head() (SEO tags), nav(), footer(), certificate dialog, ph(), page() (inner page assembly)
  pages/            one module per page, each with render() -> (filename, html)
    home.py + home.html   homepage (markup in home.html; JSON-LD structured data in home.py)
    intro.py              homepage intro overlay markup (SVG geometry)
    services.py  about.py  contact.py  notfound.py (404)
  css/              site.css (inner pages, shared)  home.css  intro.css  services.css  about.css  contact.css  404.css  fonts.css
  js/               site.js (inner pages: menu, reveals, rail, nav)  footer.js (all pages: © year, PSEB popup)
                    home-head.js  intro-head.js  intro.js  home.js  hero.js  about.js  contact.js  404.js
public/             copied to dist/ as-is: .htaccess  contact.php  robots.txt  favicons  og-image.png
                    img/  docs/  assets/brand/ (logos)  assets/fonts/  assets/vendor/ (Lenis)
dist/               BUILD OUTPUT (not in git). This folder is what gets deployed.
tools/              see §10
.github/workflows/  ci.yml (checks every PR)  deploy.yml (deploys main)
```

- **Build:** `python3 build.py`. Never edit `dist/`: it is wiped and rebuilt every time.
- **Preview:** `python3 tools/serve.py` → http://localhost:8000 (clean URLs like production). For the contact form use PHP instead: `CONTACT_DRY_RUN=1 php -S localhost:8000 -t dist tools/php-router.php` (the email is written to the temp folder, not sent).
- **Shared things live in `src/layout.py` only:** nav links, footer content, contact details, member logos, services list. The homepage renders the same data with `home=True` (its markup hooks differ: `div.act`, `#fsig`, links to `#hero`). Change them once; every page follows.
- **CSS is still per page group:** `site.css` (inner pages) and `home.css` (homepage) each carry their own copy of the tokens, nav and footer styles. A style change to nav/footer/colours must be made in **both** files. (Merging them is possible later but must be proven pixel-identical.)
- **Links and asset paths are root-absolute** (`/about`, `/img/x.jpg`): pages also render at unknown addresses (404). Use clean URLs, never `.html`.
- **Add a new inner page:**
  1. Copy `src/pages/about.py`: `from layout import *`, a `BODY` string and `def render(): return 'x.html', page(title, desc, '/x', BODY, css=['x'], js=['x'])`.
  2. Put its CSS in `src/css/x.css` (and JS in `src/js/x.js` if needed).
  3. Start the body with `section.phero.dk[data-dark]` (H1 `.t1` with a `.dot` period, `.lead`, and one brand drawing in `.hvis`).
  4. Add `.sec` / `.sec.alt` sections with `data-node` headings.
  5. End with `section.cta[data-dark]` containing `<span class="spk2" data-end>`.
  6. Add it to `PAGES` in `build.py`, to `NAV` in `src/layout.py` if it should be linked, and to `PAGES` in `tools/check.py` (sitemap and checks).
- **Add a section to an existing page:**
  - use `.sec` or `.sec.alt` (never `.dk` unless asked);
  - give the H2 `data-node` and a `data-c` colour from the palette;
  - use `data-to` to branch into a visual;
  - wrap blocks in `.rv`.
- **No inline `<script>`**: the CSP only allows script files. Put JS in `src/js/` and load it with `scripts()`/`asset()`. (`style=""` attributes are allowed.)
- **404 page:** `notfound.py` keeps `<base href="/">` from the approved build. The server sends it for any unknown address (`ErrorDocument` in `.htaccess`).
- **Images:** resize to the display size ×2 (JPEG q≈80, about 900–1280px wide), put them in `public/img/`, and give them meaningful `alt` text. Don't publish photos of people the client didn't supply.
- **Deliverable for design review:** the designer can review the site as a multi-file **Claude artifact** named "DijitalBrains - Final" (publish the built `dist/` files when asked). The real site is deployed by GitHub (§12).

---

## 8. Content and contact details (current, approved)

- **Email:** info@dijitalbrains.org
- **Phone:** +92 (41) 6071184
- **Address:** Office # 15-16, 2nd Floor, Kohinoor Plaza 1, Jaranwala Road, Faisalabad, Pakistan
- **Facebook:** https://www.facebook.com/dijitalbrains
- **LinkedIn:** https://www.linkedin.com/company/dijitalbrains/home/
- **Member of:** PSEB (Pakistan Software Export Board; registration Z-25-8656/23, valid Mar 2026 to Feb 2027; the certificate opens in the footer popup), FITCO (links to the Dijital Brains employer listing).
- **Services**, in order, with their anchors:
  1. Custom Software & Web Applications (`svc-1`)
  2. Mobile App Development (`svc-2`)
  3. AI Solutions & Automation (`svc-3`)
  4. SaaS & Product Engineering (`svc-4`)
  5. Vibe Coding to Production (`svc-5`, the dark "night" card)
- **Contact form** fields:
  - Your Name*, Email*, Company / Organization (optional);
  - How Can We Help? (the 5 services + Other);
  - Tell Us About Your Project*.
  - There is no privacy note.
- **About:**
  - Founder & Leadership: Usman Afzal (CEO). The portrait is from GITEX Global Dev Slam.
  - Event: "Data Science and AI: The Science of the Future", in collaboration with atomcamp. Usman was one of the speakers. Three photos, shown as a swipe row on mobile.
  - **Our People. Our Culture.** (formerly "The People Behind Dijital Brains"): the two approved paragraphs plus a culture paragraph, then a photo mosaic of 9 team photos (office celebrations, team trips, team dinner, GITEX). The mosaic splits photos with slanted seams; rows alternate the seam angle (`.mrow` / `.mrow.rev`). Desktop and mobile have their own row layouts (`MOS_D` / `MOS_M` in `about.py`). On desktop, hovering a photo widens it. Photos are `dist/img/culture-*.jpg`.
  - Office photo in Our Workplace and on the homepage about teaser (desktop).

---

## 9. Performance and smoothness (keep it smooth)

- **Don't animate** `filter: blur()` or `drop-shadow` per frame, and don't use `backdrop-filter`. Use radial gradients or box-shadows for glows. The nav has no blur for this reason.
- Use canvas for many moving things (particles, blocks). Skip drawing when a canvas is off-screen, or when nothing is visible (for example hero `asm≈0`).
- Inside rAF loops:
  - cache `querySelectorAll` results;
  - write to the DOM only when a value changes;
  - avoid layout reads after writes.
- Keep `will-change` only while something is moving.
- Mobile:
  - ignore height-only resizes caused by the address bar;
  - use `svh`;
  - compute pin progress from the stage height.
- After any motion or timing change, run `python3 tools/perf.py index,services,about 1440 900` and the same at `390 844`. Look for dropped frames and where they cluster (`scrollY`).

---

## 10. Testing checklist for every change

Setup once: `pip install -r tools/requirements-dev.txt && python3 -m playwright install chromium` (plus PHP; macOS has Apache built in).

1. **Rebuild and static checks:** `python3 build.py && python3 tools/check.py` (links, anchors, assets, no third-party loads, no inline JS, SEO tags, sitemap, PHP syntax).
2. **Design unchanged** (any engineering change): `python3 tools/visual_diff.py <old dist> dist` compares every page screen by screen at 390, 411 (+text zoom), 1100 and 1440 wide, with and without reduced motion. Make the old build with `git worktree add /tmp/base main && (cd /tmp/base && python3 build.py)`. A screen must differ on 3 fresh runs to count. Known noise from the site's own timing races (fine to ignore when old-vs-old shows the same): the 404 particles, the mobile "Why" tree and the mobile about-teaser chart on the homepage, and the homepage Services card text at 411 with text zoom (the card fitting sometimes re-runs after the simulated zoom).
3. **Screenshots** of a changed area: `tools/shoot.py <page> 390 844 m "<sel>:<frac>,..."`, with `--zoom 1.15` at `411 760`, and at `1440 900`. For pinned homepage scenes check a few fractions: 0, mid, end. Output in `shots/`.
4. **Mobile-only or desktop-only change:** prove the other side is unchanged with `visual_diff.py --sizes ...`.
5. **Functional:** `python3 tools/smoke.py` (contact form end to end with a dry-run mail, contact.php guards, clean URLs, 404 status, menu, PSEB popup, no overflow at 390, no CSP violations on any page).
6. **Server config** (after editing `public/.htaccess`): `python3 tools/htaccess_test.py` runs it in a real Apache.
7. **Scroll feel:** no long holds after a scene finishes, no jumps, and `perf.py` stays clean.
8. **Reduced motion:** pages still read correctly with everything static.
9. **Copy:** nothing approved was changed, and nothing was invented.

CI runs 1, 5 and 6 on every pull request.

---

## 11. Open items and ideas for later

- **Approved by the CEO (Dec 2026):** the contact form's error message ("Sorry, your message wasn't sent. Please try again in a moment, or email us at info@dijitalbrains.org.") and the share image `public/og-image.png`. Also approved: descriptive page `<title>`s ("Page topic | Dijital Brains", under 60 characters; they double as the Open Graph title). Changing title wording again needs approval.
- Privacy Policy page and footer link, once the client provides them.
- More client names and logos (5–6 more) for the slider.
- Analytics, after consent rules are decided (it will need a CSP change).
- Images could be served as WebP/AVIF for speed (re-encoding must be checked visually).
- Merge the duplicated nav/footer/token CSS of `site.css` and `home.css` (must stay pixel-identical).
- If spam gets through the honeypot/time-trap/rate-limit, add Cloudflare Turnstile (needs a CSP change).
- If more pages arrive (case studies, careers, blog): keep the rail, hero, sections and closing band pattern, and ask for approved copy first.
- The **V1-OurContent(B)** standalone homepage artifact is public. It predates later fixes and isn't the source of truth; this repository is.

---

## 12. Hosting and deployment

- **Host:** cPanel shared hosting (Apache 2.4 + PHP), web root `public_html`, https://dijitalbrains.org (https, no www).
- **Flow:** branch → pull request (CI must pass) → merge to `main` → GitHub Actions `deploy.yml` builds, checks, uploads `dist/` over SFTP (`tools/deploy.sh`) and checks the live site (`tools/live_check.py`).
- **Deploy secrets** (GitHub → Settings → Environments → `production`): `SFTP_HOST`, `SFTP_USER`, `SFTP_KNOWN_HOSTS`, `SFTP_KEY` (or `SFTP_PASSWORD`); variables `SFTP_REMOTE_DIR` (`public_html`) and optional `SFTP_PORT`.
- The deploy only adds/overwrites the site's files; the web root also holds unrelated files (e.g. `ram-resized-db.png`, `db-logo-cropped.png`) that must stay. Only `/assets/` is mirrored with deletion.
- **Server config is in the repo** (`public/.htaccess`): changes made in cPanel's editors are overwritten by the next deploy. That includes the PHP version line (cPanel MultiPHP writes it into `.htaccess`): change it in `public/.htaccess`.
- **Contact form email:** `contact.php` sends from `no-reply@dijitalbrains.org` to `info@dijitalbrains.org` with Reply-To set to the visitor. Deliverability needs SPF, DKIM and DMARC for the domain (cPanel → Email Deliverability).
- **Rollback:** revert the merge commit on GitHub (or re-run an older successful "Deploy" run from the Actions tab).

