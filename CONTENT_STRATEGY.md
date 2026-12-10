# Explain my World: Content Strategy

*Version 1.0 · 5 December 2026 · living document*

---

## 1. Mission and brand promise

**Explain my World** makes complex things simple to understand through short texts and strong visuals: infographics, timelines, maps, charts and short videos.

> **Complex things, simply shown.**
> *Komplexes, einfach gezeigt.*

Subjects range from prehistory to pension policy. What ties them together is the **method**: every topic is explained with the same visual language, the same building blocks and the same care for context and sources. The brand is the method, not one particular subject.

The website (www.explainmyworld.com) and the **Explain my World** app suite (starting with *Explain my World: Atlas*, developed in the sibling private `explain-my-world-apps` repository) share one brand, visual language, and content base.

---

## 2. Core principles

### 2.1 Short text, rich visuals
Text is short and plain. Visuals do the heavy lifting: infographics, timelines, maps, labelled images, comparison rows, step-by-step strips, charts and short video clips.

### 2.2 Always let the reader zoom out (context first)
Every piece shows the bigger picture: **where, when, and what else was happening in the world at the same time.** The context is not mentioned once. It stays **visible and easy to come back to.**

*Why:* in many history podcasts (e.g. "History Daily"), the date is mentioned once, at the start. Miss that moment and the whole episode is hard to place. Our content must never work like that.

How we do it:

- **Context bar:** a small strip that stays visible on every story page (e.g. *📍 Berlin · 9 Nov 1989 · Cold War*). Tapping it opens the full timeline.
- **"Meanwhile in the world" strip:** 3–5 events from the same period elsewhere, e.g. *"While Rome was being founded, the Greeks were already holding Olympic Games."*
- **Zoom slider (scale):** your lifetime → a century → recorded history → Earth's history. Especially useful for pillar A (deep time, evolution).
- **Context in politics (pillar B), along two axes:**
  - **Over time:** how did we get here (e.g. pension reforms since 1957)?
  - **Across countries:** how do other countries handle it (e.g. pension systems in France, Sweden, the Netherlands)?
- **In audio and video:** repeat the context anchor regularly, not just once at the beginning.

**Rule:** no piece is published without its *where / when / what else* anchor.

### 2.3 Own research, always up to date, always sourced
- Inspiration material (e.g. the children's book in `/Inspiration`) is used **for format only**. Older books may not reflect current research.
- Every topic is researched fresh from current, credible sources.
- **Every piece has a "Sources" drawer**, including kids' content.
- **Every piece shows a "Last checked" date.**
- **"Science changed its mind" box:** where knowledge has been revised (e.g. human origins, which changed a lot in the last 20 years), we say so openly. Updates become content, not a weakness.

### 2.4 Neutral on politics
For pillar B, see section 6. We show facts, trade-offs and positions. We do not campaign.

### 2.5 Bilingual from day one (German + English)
See section 8.

### 2.6 Original work only
Illustrations, texts, characters and data visualisations are our own or properly licensed. Inspiration sources shape the *format*, never the content or artwork.

---

## 3. The three content pillars

| | **A: Knowledge** (*Wissen*) | **B: Germany Explained** (*Deutschland erklärt*) | **C: History Bites** (*Geschichte kompakt*) |
|---|---|---|---|
| What it is | A deep, lasting topic "book" | Current policy, decoded | One story, one moment |
| Unit | Dossier of 6–8 chapters | Explainer + data tracker | Single 2–3 minute read |
| Audience | Kids 9+ and curious adults | Adults, voters, students, expats | Everyone, made to be shared |
| Shelf life | Years | Months (needs updates) | Years |
| Tone | Warm, full of wonder | Neutral, precise, sourced | Punchy, funny, surprising |
| Pillar colour | Green | Blue | Orange |

### Pillar A: Knowledge
Basic knowledge for kids and adults: history, prehistory, biology, the Earth, the human body and more.

**Inspiration:**
- The *"Was ist Was"* books (German children's encyclopaedia series): short texts, rich illustrations, a clear structure.
- The children's book scanned in `/Inspiration` ("The Story of Us", human evolution), used as a **format** reference: chapter structure, fact cards, labelled photos, step-by-step strips, maps, timelines, glossary, discussion questions.

### Pillar B: Germany Explained
Politics and economics, mostly focused on Germany. Complex topics visualised with infographics, short videos and simple texts.

**Key topics:**
- **Fiscal policy:** federal budget, the debt brake (*Schuldenbremse*), special funds (*Sondervermögen*)
- **Pensions:** the growing funding gap in the statutory pension system (*gesetzliche Rentenversicherung*), demographics, the federal subsidy. **This is the lead topic.**
- **Energy policy:** the *Energiewende*, electricity prices, the grid, the energy mix
- **Defence:** Bundeswehr, NATO, defence spending
- **The European Union:** how it works, who decides, what it costs and brings

### Pillar C: History Bites
Bite-sized history that is easy to understand.

**Inspiration:** the "History-Show" (also known as "Zip & Zap") YouTube playlist: short, entertaining, easy history. We are **not** doing videos as the main format. We do **visually rich texts, infographics, timelines** and, where it fits, short videos.

### How A and C relate
Both cover history, so they are separated by **depth, not topic.**
- **C is the snack, A is the meal.**
- Every History Bite ends with *"Want the whole story? → Dossier"*.
- Bites bring readers in; dossiers keep them.

---

## 4. Module library (shared building blocks)

Taken from the formats of the reference book and adapted for all three pillars. They are built as reusable components for the web and the app.

| Module | Origin in the reference book | Pillar A | Pillar B | Pillar C |
|---|---|---|---|---|
| **Fact File card** | "Fossil Fact File" (name, pronunciation, lived) | Species, planets, organs | **Policy Fact File:** law, year, cost, who decided | Person or event card |
| **Step strip** | How a fossil forms, in 4 steps | Processes | "How an EU law is made" | "How it unfolded, hour by hour" |
| **Then-vs-now row** | Skull/brain size over time | Evolution, technology | Workers per pensioner, energy mix by year | Before/after |
| **Labelled picture** | Photos with arrow captions | Anatomy, artifacts | Annotated charts | Paintings, maps |
| **Timeline** | DNA-helix timeline | Prehistory | Reform history | Core of every bite |
| **Map** | Neanderthal range, spread of humans | Migration | EU, power grid, Bundeswehr | Battles, trade routes |
| **"Meet…" profile** | "Meet Mary Leakey" | Scientists | Institutions (Bundesbank, Rentenversicherung) | The main character |
| **Original-source artifact** | Newspaper clipping, Darwin's letter | Discovery stories | Quotes from a bill | Diary entry or headline from that day |
| **Competing ideas panel** | "Ideas 1–4: why did Neanderthals vanish?" | Open science questions | **For / against positions** (key to neutrality) | Myths vs. facts |
| **Glossary + "Think about it"** | Glossary, "Chat about the book" | Learning check | "What it means for you" | Quiz question to share |

**Modules for the zoom-out principle (all pillars):**
- **Context bar** (sticky where/when anchor)
- **"Meanwhile in the world" strip**
- **Zoom slider / scale bar**
- **Sources drawer + "Last checked" date**
- **"Science changed its mind" box**

**Extra modules for pillar B:**
- **Money-flow charts** (Sankey): where the money comes from and goes (federal budget, pension fund)
- **"What it means for you" calculators** (e.g. contributions vs. expected pension)
- **Data trackers** that update over time (e.g. energy mix, debt ratio)
- **Country comparison** (Germany vs. peers)

---

## 5. Formats and media

| Format | Status | Notes |
|---|---|---|
| Illustrated article / dossier chapter | Core | Short text + modules |
| Interactive infographic | Core | Charts, timelines, maps, calculators |
| Short vertical video (30–60 s) | Core, **as a by-product** | Made from the same illustrations and charts, for Shorts/Reels/TikTok, linking back to the article. Pillar C is the best fit. |
| **AI podcast** | **Phase 2 (future)** | See below |

### AI podcasts (future format)
*Why:* listening is a great way to learn while doing the dishes, driving etc. Example: when the founder wanted to learn about quails, an AI-generated podcast on the topic turned out to be really enjoyable.

Rough technical path (not decided yet):
1. **Script:** an AI turns a finished, fact-checked article into a two-host conversation. A human checks it for accuracy.
2. **Voices:** text-to-speech in German and English.
3. **Publishing:** an MP3 file plus a podcast RSS feed. Both are static files, so the current static hosting can serve them. Apple Podcasts and Spotify subscribe to the feed. Later, a player in the app.
4. **Rules:** clearly labelled as AI-generated. Applies the zoom-out principle by restating date and context throughout.

**Plan:** once about 10 solid articles exist, pilot with 2–3 History Bites (the most story-like format).

---

## 6. Editorial rules for pillar B (trust)

- **Strict neutrality:** facts → trade-offs → positions of the different sides. No party is graded.
- **Every number has a source** and a "Sources & method" drawer. Typical sources: Destatis, Deutsche Rentenversicherung, Federal Ministry of Finance (BMF), Bundesbank, Fraunhofer ISE, AG Energiebilanzen, Eurostat, OECD.
- **"Last updated" date** on every piece.
- **Evergreen explainers, not news.** We don't race the news; we are where people go to *understand* it.
- **Every explainer ends with "What it means for you"** in plain language.

---

## 7. Site structure and navigation

- **Home:** a mix of featured stories, colour-coded by pillar (like the coloured page borders in the reference book).
- **Three sections:** Knowledge / Germany Explained / History Bites.
- **Find by question** (e.g. *"Why is electricity so expensive?"*) rather than only by category.
- **Cross-links make it one world:**
  - Energiewende (B) → "How does electricity work?" (A)
  - Pensions (B) → "Why are we getting older?" (A)
  - The EU (B) → "1957: six countries sign a treaty" (C)
- **Structured content:** modules are stored as data, not baked into pages, so the website and the app show the same stories.

### The wider universe: sister sites
Explain my World is part of a small family of explainer sites by the same maker:
- **[dogsizecomparison.com](https://dogsizecomparison.com/):** compare dog breeds side by side, to scale.
- **[animalsize.com](https://animalsize.com/):** wild and prehistoric animals compared to scale.

**Phase 1:** linked prominently from the home page and footer ("More from our universe").
**Later:** deeper integration, e.g. size comparisons embedded in pillar A dossiers (dinosaurs, prehistoric animals → animalsize.com), and a shared visual identity across the family.

---

## 8. Bilingual (German + English) from day one

- **No text baked into images.** All chart and illustration labels come from text files, so one graphic serves both languages. This is the most important technical rule.
- **URL structure:** `/de/…` and `/en/…`, with `hreflang` tags linking each translation. The app uses the same text files.
- **Workflow:** write in one language → AI translation → human review. Neutral political wording needs careful checking in both languages.
- **Opportunity:** in English, "Germany Explained" also reaches expats, international students and foreign journalists, an audience with few good resources.
- **No gendering in German:** always use the generic masculine (e.g. "Forscher", not "Forschende", "Forscher*innen" or "Forscher:innen").
- **Video:** subtitles in both languages from the start. A second voiceover can come later.
- **App Store:** English as primary language, plus a German localization.

---

## 9. Launch slate (about 3 per pillar)

**A: Knowledge**
- "Where do humans come from?" (prehistory, closest to the reference format, freshly researched)
- "Dinosaurs" (link to animalsize.com)
- "How does the heart work?"

**B: Germany Explained**
- "The pension gap explained": how many contributors per pensioner, the federal subsidy, the options
- "The Energiewende in 6 charts"
- "The debt brake (Schuldenbremse) and special funds (Sondervermögen)"

**C: History Bites**
- "The Wall fell because of a note" (9 November 1989)
- "Was Napoleon really short?"
- "Why the Romans had no zero"

---

## 10. Publishing pace (realistic for a small team)

| Pillar | Pace |
|---|---|
| C: History Bites | 1 per week (also feeds the video channel) |
| B: Germany Explained | 1 every 2 weeks, plus updates to existing pieces |
| A: Knowledge | 1 dossier per quarter, released one chapter per week |

---

## 11. Decision log

| Date | Decision |
|---|---|
| 2026-12-05 | Three pillars defined: A Knowledge, B Germany Explained, C History Bites |
| 2026-12-05 | Core principle: always let the reader zoom out (context first) |
| 2026-12-05 | Bilingual (DE + EN) from day one |
| 2026-12-05 | Inspiration material is used for format only; all content gets its own up-to-date research |
| 2026-12-05 | AI podcasts noted as a future format (Phase 2); technical approach open |
| 2026-12-05 | Sister sites (dogsizecomparison.com, animalsize.com) stay part of the universe; linked in Phase 1 |
| 2026-12-05 | German texts never use gender-neutral forms: generic masculine only |
| 2026-12-07 | Brand-first app suite naming (`Explain my World: <Topic>` / short localized Home Screen names) and 2-repo split (`explain-my-world` public web + `explain-my-world-apps` private monorepo) |
| 2026-12-10 | Space's Sky Finder spun off as a free standalone app, *Explain my World: Night Sky* (DE: *Sternbilder*; first planned as *Constellations*, which is over the 30-character App Store title limit); free as a traction funnel in a crowded category. Sets itself apart through the method: tap a star/constellation for a short explainer, myths and astronomy history (pillar C), each ending in "go deeper" links to Space and explainmyworld.com. Sky Finder stays in Space; sky engine shared as a Swift package |
