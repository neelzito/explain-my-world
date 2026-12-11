# Explain my World: Brand & Content Strategy

*Version 2.0 · 11 December 2026 · living document*

> **What changed in 2.0:** Explain my World is now an **app brand first**. The apps are the product; the website promotes them and brings some app content to the web. The brand stays **completely out of politics**. The app suite targets **three languages: English, German and Cantonese**. The old three-pillar web plan (Knowledge / Germany Explained / History Bites) is retired. See the decision log (section 12).

**Related documents (apps repository `explain-my-world-apps`, private):**
- `docs/BRAND_AND_ARCHITECTURE.md`: naming, bundle IDs, repos, media storage, shared code
- `docs/APP_IDEAS.md`: the full app lineup and roadmap
- `docs/UK_CURRICULUM_MAP.md`: UK National Curriculum alignment (KS1 and KS2)

This document is the source of truth for the **brand, editorial rules, languages and the website**. The apps repository is the source of truth for **which apps exist and how they are built**.

---

## 1. Mission and brand promise

**Explain my World** makes the world easy to understand for curious kids, through short, plain text and rich interactive visuals.

> **Complex things, simply shown.**
> *Komplexes, einfach gezeigt.*
> *化繁為簡，一看就懂。* *(Traditional Chinese, proposed; to be confirmed by a native speaker)*

The brand is the **method**, not a single subject: the same visual language, the same building blocks and the same care for context and sources in every app and on every page.

---

## 2. Two channels, two jobs

| | **Apps** (the product) | **Website** (the showcase) |
|---|---|---|
| Job | Teach: interactive, deep, offline | Get the apps found, trusted and downloaded |
| Audience | Kids aged about 5–10 | Parents, teachers, schools, and curious people arriving from search |
| Content | Full interactive experiences, narration, quizzes | App pages, plus selected web versions of app content |
| Languages | English, German, Cantonese | Same three, phased in (see section 6) |
| Money | Paid apps / in-app unlocks, a free app as a funnel, no ads | No ads, no tracking. Exists to support the apps |

**Rule of thumb:** the web gives a taste, the app gives the whole meal. Every piece of web content ends with a way into the matching app.

---

## 3. Who we make this for

- **Kids aged about 5–10** use the apps. Read-aloud narration means pre-readers can use them too.
- **Parents** choose and pay. They care about safety (no ads, no tracking, parental gates), quality and real learning value.
- **Teachers and schools** look for curriculum fit. The apps map closely to the UK National Curriculum (KS1 and KS2).
- **Curious adults** are welcome on the website. A well-made explainer works for every age.

---

## 4. Editorial principles (apps and website)

### 4.1 Short text, rich visuals
Text is short and plain. Visuals carry the explanation: interactive maps, timelines, cutaways, comparisons, labelled pictures and step-by-step strips.

### 4.2 Always let the reader zoom out (context first)
Every topic shows the bigger picture: **where, when, how big, and what else was happening in the world.** The context stays visible and easy to come back to, never mentioned just once.

*Why:* in many history podcasts (e.g. "History Daily") the date is mentioned once at the start. Miss that moment and the episode is hard to place. Our content must never work like that.

Building blocks: a **context bar** (where and when), a **zoom-out timeline or scale** (e.g. Earth → planets → Sun → Milky Way, or "that evening → the year → the era"), a **"Meanwhile in the world" strip**, and **scale comparisons**.

### 4.3 Own research, up to date, sourced
- Every topic is researched fresh from current, credible sources. Inspiration material (e.g. the children's book in `/Inspiration`) shapes the **format only**.
- **Sources and a "Last checked" date** for every piece, in a form that fits the medium (a drawer on the web, a parents' area in the apps).
- **"Science changed its mind" boxes** where knowledge has been revised. Updates become content, not a weakness.

### 4.4 No politics
Explain my World stays **completely out of politics**.
- **In:** science, nature, geography, space, technology, and history told as history (what happened, how people lived, why it matters).
- **Out:** current politics, parties, elections, policy debates, ideology, and opinion pieces.
- **Grey zones** (e.g. recent history, borders, flags, contested place names) are handled factually and calmly, with no side taken. When in doubt, leave it out.

### 4.5 Maps and borders: "as it is on the ground"
Maps take sides even when we don't want them to. One policy applies in all languages, all apps and on the website (decided 2026-12-11):
- **Show who actually administers an area today.** Example: Taiwan is shown and described as administered separately from mainland China.
- **Disputed borders are drawn as dashed lines**, never hidden and never resolved in anyone's favour.
- **A calm, factual note where it matters:** "Some countries see this differently." No arguments, no blame.
- **Capitals:** the city where the government actually sits, with a note where this is disputed (e.g. Jerusalem).
- **Names:** use the name most common in the reader's language and mention a widely used alternative where one exists (e.g. Persian Gulf / Arabian Gulf, Sea of Japan / East Sea, Falkland Islands / Islas Malvinas).
- **Distribution:** map apps are not offered in the mainland China App Store, where published maps need official approval. The Hong Kong storefront is separate.

### 4.6 Kid-safe and respectful
No ads, no tracking, parental gates for links and purchases, no frightening content without context. Warm, curious tone. Never talk down to kids.

### 4.7 Original work only
Illustrations, texts, characters, narration and data visualisations are our own or properly licensed.

---

## 5. Building blocks (shared by apps and web)

The same modules appear in the apps (in the shared `EMWCore` package) and on the website, so the brand looks and feels like one family.

| Module | What it does |
|---|---|
| **Fact File card** | Key facts at a glance (name, size, when, where) |
| **Step strip** | A process in 3–5 steps (a fossil forms, a volcano erupts) |
| **Then vs. now** | Comparison across time (a coastline in 1840 vs. today) |
| **Labelled picture / cutaway** | Tap or read labels on an illustration |
| **Timeline** | Events in order, with a zoom-out view |
| **Map** | Where things are, with layers |
| **"Meet…" profile** | A person behind a discovery or an explorer |
| **Competing ideas / myth vs. fact** | Open questions and common mistakes |
| **Context bar + zoom out** | Always-visible where and when, with a zoom-out timeline |
| **"Meanwhile in the world" strip** | What else happened at the same time |
| **Scale comparison** | How big, how far, how old, in kid-friendly terms |
| **Sources + "Last checked"** | Trust, especially for parents and teachers |
| **"Science changed its mind" box** | Honest updates |
| **Think about it / quiz / passport stamps** | Reflection and motivation |

---

## 6. Languages: English, German, Cantonese

- **No text baked into images.** All labels come from text files, so one illustration serves every language. This is the most important technical rule.
- **Write once, adapt carefully:** write in one language → AI-assisted translation → review by a fluent human. For kids, the tone must feel natural, not translated.
- **German: no gendering.** Always use the generic masculine (e.g. "Forscher", not "Forschende", "Forscher*innen" or "Forscher:innen").
- **Cantonese:**
  - **Narration** is spoken Cantonese.
  - **On-screen text** is **Standard Written Chinese in Traditional characters** (Hong Kong conventions), not colloquial written Cantonese. It is easier to source, check and reuse, and it is what children learn to read at school in Hong Kong.
  - Native-speaker review is required before release.
- **Website:** `/en/`, `/de/`, and later a Cantonese section (e.g. `/zh-hk/`, `hreflang="zh-Hant-HK"`). Cantonese pages are added when the first app ships in Cantonese.
- **App Store:** English as primary language, plus German and Traditional Chinese (Hong Kong) localizations.

---

## 7. The app suite (summary)

Details live in the apps repository (`docs/APP_IDEAS.md`, `docs/BRAND_AND_ARCHITECTURE.md`).

- **Naming:** brand-first App Store titles, `Explain my World: <Topic>` (max. 30 characters), plus short localized Home Screen names (max. 13 characters).
- **First apps:** *Atlas* (paid with a full-world unlock), *Space*, and *Night Sky* (free, a funnel into the paid apps).
- **Roadmap:** core science, geography and history explorers (e.g. Volcanoes, Animals, Dinosaurs, Early Humans, Human Body, Oceans, Dogs), a **City Explorer** series (Hong Kong, Singapore, later London), and curriculum-gap topics (e.g. Light, Electricity, Explorers).
- **Platforms:** iPad first, with iPhone and Apple Silicon Mac. Offline first.
- **Cantonese fits naturally** with the Hong Kong and Singapore city apps and the suite's Hong Kong audience.

---

## 8. The website

### 8.1 Role
1. **Showcase the apps** and get them downloaded.
2. **Earn trust** with parents and teachers (safety, quality, curriculum fit, who is behind it).
3. **Host what Apple requires:** a privacy policy and a support page for every app.
4. **Bring selected app content to the web** so search engines can find it, with a clear path into the app.

### 8.2 Proposed structure

| Section | Content |
|---|---|
| **Home** | Brand promise, the app shelf, one featured "Explore" piece, trust signals (no ads, no tracking, offline, curriculum-aligned) |
| **Apps** | One page per app: what it is, screenshots or video, age range, languages, devices, price, App Store link, privacy and support |
| **Explore** | Web versions of app content, each with an app call-to-action (e.g. Atlas country and continent pages, dossiers) |
| **Parents & Teachers** | How the apps work, safety, UK curriculum mapping, Family Sharing, classroom use |
| **About** | The method and principles (this document, in short), the maker (MILIVON), contact |
| **Support · Privacy · Legal** | Per-app support and privacy sections (already live), publisher page |
| **Our universe** | Sister sites dogsizecomparison.com and animalsize.com (footer and fitting pages) |

### 8.3 App content on the web
- **One content base:** the apps' structured content (`content/<app>/` JSON in the apps repository) is the source. Web pages are generated from it later rather than written twice. *(Decided 2026-12-11: start now, beginning with Atlas.)*
- **Atlas is live on the web (as generated pages):** `python3 _src/tools/make_atlas.py` reads `content/atlas/` from the apps folder and writes an Atlas hub, 7 continent pages and pages for the 30 featured countries (EN/DE) into `_src/pages/*/explore|entdecken/atlas/`; then `python3 build.py`. Countries without hand-written content appear only in the continent tables, so there are no thin pages. Policy notes and data fixes live in `_src/data/atlas_policy.json`; App Store links in `_src/data/apps.json`.
- **Teaser, not copy:** the web shows enough to be useful and findable. The app adds interactivity, narration, quizzes and the full depth.
- **Every web piece links to its app.** Pairings that already exist:
  - *Where do humans come from?* → *Early Humans* app
  - *How wolves became dogs* → *Dogs* app (and dogsizecomparison.com)

### 8.4 SEO and discovery
- Sitemap, `robots.txt` and Google Search Console are already set up. New pages are added to the sitemap automatically.
- App pages target app-type searches ("world atlas app for kids"). Explore pages target question searches ("how did wolves become dogs").
- Each app page links to its App Store listing, and each App Store listing links back to its app page.

---

## 9. Formats and media

| Format | Where | Status |
|---|---|---|
| Interactive explorer (map, cutaway, timeline, sandbox) | Apps | Core |
| Studio narration (read-aloud) | Apps | Core, in all app languages |
| Illustrated web explainer / dossier | Website | Core for "Explore" |
| App preview videos (15–30 s) | App Store, website, social | Core marketing asset |
| Short vertical videos | Social, linking to app pages | By-product of app visuals |
| AI podcast | Web / podcast apps | Parked. Possible later as a narrated audio companion to app topics |

---

## 10. What happens to the current website content

| Current content | Plan |
|---|---|
| "Germany Explained" section and its cards (pensions, Energiewende, debt brake, EU) | **Remove** (no politics) |
| "History Bites" section | **Fold into "Explore"** as short stories that connect to history apps (e.g. *Ancient Worlds*, *Explorers*) |
| *The Wall fell because of a note* (preview, not indexed) | **Archived** (source kept in `_src/archive/`, not built or published) |
| *Napoleon* and *Romans' zero* (planned) | Keep as possible Explore stories for future history apps |
| *Where do humans come from?* dossier | **Keep** in Explore, add an *Early Humans* app call-to-action |
| *How wolves became dogs* dossier | **Keep** in Explore, add a *Dogs* app call-to-action |
| "Knowledge" section | **Becomes "Explore"** |
| Per-app privacy and support sections | **Keep.** Later move into the individual app pages |
| About page | **Rewrite** around the apps and the method |

---

## 11. Open decisions

1. **Web generation from app content:** *how* the website build reads the apps' `content/` JSON (decided: start now).

---

## 12. Decision log

| Date | Decision |
|---|---|
| 2026-12-05 | Three web pillars defined: A Knowledge, B Germany Explained, C History Bites *(retired 2026-12-11)* |
| 2026-12-05 | Core principle: always let the reader zoom out (context first) |
| 2026-12-05 | Bilingual (DE + EN) from day one *(extended to EN/DE/Cantonese on 2026-12-11)* |
| 2026-12-05 | Inspiration material is used for format only; all content gets its own up-to-date research |
| 2026-12-05 | AI podcasts noted as a future format *(parked on 2026-12-11)* |
| 2026-12-05 | Sister sites (dogsizecomparison.com, animalsize.com) stay part of the universe |
| 2026-12-05 | German texts never use gender-neutral forms: generic masculine only |
| 2026-12-07 | Brand-first app suite naming (`Explain my World: <Topic>` / short localized Home Screen names) and 2-repo split (`explain-my-world` public web + `explain-my-world-apps` private monorepo) |
| 2026-12-10 | Space's Sky Finder spun off as a free standalone app, *Explain my World: Night Sky* (DE: *Sternbilder*); free as a traction funnel. Each star or constellation explainer ends in "go deeper" links to Space and explainmyworld.com. Sky engine shared as a Swift package |
| 2026-12-11 | **Apps first:** Explain my World is an educational app brand. The website mainly promotes the apps and brings selected app content to the web |
| 2026-12-11 | **No politics** under the Explain my World brand. "Germany Explained" (pillar B) dropped |
| 2026-12-11 | **Three languages** for the app suite: English, German, Cantonese |
| 2026-12-11 | Cantonese on-screen text: **Standard Written Chinese, Traditional characters**; narration in spoken Cantonese |
| 2026-12-11 | Wall story archived (not on the website for now) |
| 2026-12-11 | Start generating web pages from app content now, beginning with Atlas |
| 2026-12-11 | Traditional Chinese tagline proposed: 化繁為簡，一看就懂。 (pending native-speaker check) |
| 2026-12-11 | Map policy: **"as it is on the ground"** (de facto administration, dashed disputed borders, neutral notes); map apps not offered in the mainland China App Store |
