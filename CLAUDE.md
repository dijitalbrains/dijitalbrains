# CLAUDE.md — Dijital Brains website

Read this whole file before changing anything. It records what the site is, how it looks and moves, how it is built, and the decisions the client (Dijital Brains: owner/CEO **Usman Afzal**, designer **Furqan**) has already made. Many rules below exist because something was tried and rejected. Don't undo them.

---

## 1. What this is

- Marketing website for **Dijital Brains**, a founder-led software engineering company in Faisalabad, Pakistan. It has worked since 2006, for clients locally and worldwide.
- Tagline: **Making Ideas Happen.**
- Pages: `index.html` (Home), `services.html`, `about.html`, `contact.html`, `404.html`.
- Status: design approved as **"DijitalBrains - Final"**. It is a static front end with no backend, and the contact form isn't connected.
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
   - Each is an SVG in `dist/img/clients/` (currently the name outlined as paths in Inter Tight; swap in a real logo file with the same name when one arrives).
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

### Colour tokens (`:root` in `build/common.py` and the homepage `<style>`)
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
- Both load from Google Fonts.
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
- **Photos:** `pic(src, alt, cls, object-position)` in `about.py` makes a `figure.pic` with radius 22. Use `.wide` (16:10) or `.tall` (4:5). Images go in `dist/img/`.
- **Photo placeholder:** `ph(title, note)` draws a striped box with a camera icon. Only use it when the client says a photo will come later.
- **Chips:** pill labels with a white background and a `#DCE3EA` border (for example 2006 / Today, or the 404 status chip).
- **Closing band `.cta`:**
  - every inner page ends with the blue band, a headline, a lead, a white `.btn.lt`;
  - it also holds the end spark `<span class="spk2" data-end>` (the rail ends here and the spark lights).
- **Footer** (same on every page; `footer()` in `common.py`; the homepage has its own copy, see §7):
  - logo + "Making Ideas Happen." + one-line description;
  - **Member of: PSEB (first), FITCO (second)** on white tiles. The PSEB tile opens a popup (`dialog#certd`) showing the PSEB certificate image (`img/pseb-certificate-2026.jpg`) (no PDF button; `docs/PSEB-Company-Certificate-2026.pdf` is only a fallback for browsers without `<dialog>`). The FITCO tile links to https://fitco.pk/employer-listing/dijital-brains/ in a new tab;
  - Services (5 links to `services.html#svc-1..5`), Company, Connect;
  - Connect holds email, phone, address and round Facebook/LinkedIn buttons;
  - giant faded "Dijital Brains" wordmark;
  - small © line (year set by JS).
  - On desktop the columns are `minmax(0,1fr) repeat(3,max-content)` with equal gaps.

### Brand assets
- `assets/mark.png` (triangle logo, 207×160, transparent).
- `assets/word.png` (wordmark, 593 wide). The J of "DIJITAL" sits at 12.6%–17.4% of its width.
- `pseb.png`, `fitco.png` (member logos).
- These are inlined as base64 by `common.py`. Photos are plain files in `dist/img/` (`ceo.jpg`, `event1-3.jpg`, `office.jpg`).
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

### Homepage (`dist/index.html`)

| Scene | Height (vh) | What happens |
|---|---|---|
| **Intro** (overlay `#intro`, about 3.7s, fixed timing, not load-based) | — | Dark. A spark drops in, then splits: green traces the left half of the logo triangle and blue the right; circuits and pads draw; the real logo fades in with a glow; the wordmark sweeps in; the "j" lights lime with a tiny hop; "Making Ideas Happen." appears; a 000–100 counter and bar run; a glowing seam runs down the centre and the screen opens like two doors. Plays **only on first visit or refresh**: inner pages leave a `sessionStorage` / `window.name` note `dbnav` on link click, which the homepage reads to skip. Tap skips. Scroll is locked while it plays. |
| **Hero** `#hero` | 200 | "Great Ideas." caption and spark, then the signal line travels to the visual. Canvas `#brain` (2D): blocks fly in and lock into a 3×3 / 2×2 / 1 stepped pyramid as the user scrolls (`DBH.asm` 0→1): green from the left, blue from the right, centre column two-tone. The top **idea** block lights lime with a sparkle (`DBH.fire`); floor traces and pads appear and signal packets keep arriving from both sides. Then `#hcopy` shows the H1 "Great Ideas. Built Together." and CTAs. |
| **Clients** `#clients` | auto | Stats `#stats` and slider `#mq`: client logo, our mark, client logo, our mark at equal spacing (`margin-right` on each item, never flex `gap`, so the −50% loop stays seamless). The list is the `CL` array in the homepage script; the set is rendered twice and slides 50% in 90s (70s on mobile). |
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
- **Rail** (`common.py` JS):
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

- **Plain HTML, CSS and JavaScript.** No framework and no bundler. Each page is one self-contained HTML file.
  - Logos are inlined as base64.
  - Photos live in `dist/img/`.
- **Python 3 build scripts** (`build/`) generate the inner pages from shared parts in `common.py`: `HEAD` CSS, `nav()`, `footer()`, `ph()`, the rail and menu `JS`, and `page()`.
- **SVG** for all drawings, lines and illustrations. **Canvas 2D** for the hero blocks and the 404 particles.
- **Lenis 1.1.13** (jsDelivr CDN) for smooth wheel scrolling. It is on for fine pointers only; touch scrolling stays native.
- **Google Fonts:** Inter Tight and Inter.
- No three.js any more (the brain was removed).
- **Testing:** Playwright and Chromium (`tools/shoot.py`, `tools/perf.py`).
- **Hosting:** not set up yet. On real hosting:
  - serve `404.html` for unknown paths;
  - connect the form (for example Resend, Formspree or a small API);
  - add a privacy page when it exists.
  - A later move to Astro or Next.js components is an option, but not required.

---

## 7. Project structure and workflow

```
CLAUDE.md
assets/         mark.png word.png pseb.png fitco.png      (inlined by common.py)
build/
  common.py     shared tokens/CSS (HEAD), nav(), footer(), MEMB_TPL, CONNECT, ph(), rail+menu JS, page()
  services.py   about.py   contact.py   p404.py           (one generator per inner page -> dist/)
  intro.py      injects the intro into dist/index.html between <!--INTRO-*--> markers (idempotent)
  build.py      runs the generators (add --intro to re-inject the intro)
dist/           the website: index.html services.html about.html contact.html 404.html img/
tools/          shoot.py (screenshots, optional --zoom 1.15)   perf.py (frame-time scroll test)
```

- **Rebuild the inner pages:** `python3 build/build.py`. Never hand-edit `dist/services.html`, `about.html`, `contact.html` or `404.html`; edit their generator or `common.py`, then rebuild.
- **The homepage `dist/index.html` is maintained by hand.** It has its own copy of the nav, footer, tokens and JS. **Any shared change must be made in both places:** `common.py` for the inner pages, and `dist/index.html` for the homepage. This applies to footer content, member logos, contact details, the nav and colours.
  - Make homepage edits with exact string replacements, and assert each target appears exactly once.
  - The homepage main `<style>` ends at the first `</style>`; the intro's own style block follows it.
- **Add a new inner page:**
  1. Copy the pattern of `about.py`: `from common import *`, then `CSS`, `BODY` and optional `JS` strings.
  2. Write `open(DIST/'x.html','w').write(page(title, desc, 'x.html', CSS, BODY, JS))`.
  3. Start the body with `section.phero.dk[data-dark]` (H1 `.t1` with a `.dot` period, `.lead`, and one brand drawing in `.hvis`).
  4. Add `.sec` / `.sec.alt` sections with `data-node` headings.
  5. End with `section.cta[data-dark]` containing `<span class="spk2" data-end>`.
  6. Add the page to `nav()` items in `common.py` **and** to the homepage nav, drawer and footer if it should be linked.
  7. Add it to `build.py`.
- **Add a section to an existing page:**
  - use `.sec` or `.sec.alt` (never `.dk` unless asked);
  - give the H2 `data-node` and a `data-c` colour from the palette;
  - use `data-to` to branch into a visual;
  - wrap blocks in `.rv`.
- **404 page:** `p404.py` adds `<base href="/">` so its links work from any unknown address. This assumes the site sits at the domain root; if it's hosted in a subfolder, change the base to that folder.
- **Images:** resize to the display size ×2 (JPEG q≈80, about 900–1280px wide), put them in `dist/img/`, and give them meaningful `alt` text. Don't publish photos of people the client didn't supply.
- **Deliverable:** the designer reviews the site as a multi-file **Claude artifact** named "DijitalBrains - Final". Publish the `dist/` files (HTML and `img/`) when asked.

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
- After any motion or timing change, run `python3 tools/perf.py index.html,services.html,about.html 1440 900` and the same at `390 844`. Look for dropped frames and where they cluster (`scrollY`).

---

## 10. Testing checklist for every change

1. **Rebuild:** run `python3 build/build.py`. There should be no console errors on any page (shoot.py prints `errors: none`).
2. **Screenshots** of the changed area:
   - `tools/shoot.py <page> 390 844 m "<sel>:<frac>,..."`;
   - with `--zoom 1.15` at `411 760`;
   - at `1440 900`.
   - For pinned homepage scenes, check a few fractions: 0, mid, end.
3. **Mobile-only or desktop-only change:** pixel-compare the other side before and after. Expect only animation-timing noise.
4. **No horizontal overflow:** `document.documentElement.scrollWidth === innerWidth` at 390.
5. **Scroll feel:** no long holds after a scene finishes, no jumps, and perf.py stays clean.
6. **Reduced motion:** pages still read correctly with everything static.
7. **Copy:** nothing approved was changed, and nothing was invented.

---

## 11. Open items and ideas for later

- Connect the contact form, and add a real success flow and spam protection.
- Privacy Policy page and footer link, once the client provides them.
- More client names and logos (5–6 more) for the slider.
- SEO: per-page meta descriptions are set. Still to add: Open Graph and Twitter images, structured data (Organization and LocalBusiness with the address), a sitemap, and a `robots.txt`.
- A proper favicon set (it currently uses the inlined mark).
- Hosting: serve `404.html` for unknown routes, use cache headers, and consider self-hosting the fonts and Lenis.
- Analytics, after consent rules are decided.
- If more pages arrive (case studies, careers, blog): keep the rail, hero, sections and closing band pattern, and ask for approved copy first.
- The **V1-OurContent(B)** standalone homepage artifact is public. It predates later fixes and isn't the source of truth; `dist/index.html` is.
