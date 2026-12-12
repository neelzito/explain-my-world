# Explain my World • One sky, many worlds

Website concept and delivery plan · 12 December 2026

[Open the responsive visual study](home-study.html). It shows the first two sections using real artwork. Navigation and buttons are illustrative. The production plan below covers the whole site.

## The idea

Open a picture book to a double-page spread. A red sailboat rides the curve of Earth, a rocket rises past Saturn, and a gold constellation hangs over a pine ridge. All three live under one painted sky. Each scene is a door into an app. A child should be able to point to a destination before they can read its name. A parent should immediately understand what their child can do there.

The current homepage asks people to read a dossier and choose among editorial categories. Replace that first decision with **which app would you like to explore?** Keep the articles and maps as useful entry points from search. Every app is presented as available now, with equal visual weight and a direct route to its listing. No waitlists, roadmap slots or launch labels.

**Primary journey** — choose an illustrated world → see the real app and its download button → open the App Store. A visitor arriving at a country page should also be able to reach the Atlas listing in one tap. A teacher should be able to choose an activity by topic and see which device it needs.

## Homepage, in reading order

1. **Masthead.** A compact gold star and the full Explain my World wordmark share the sky. Apps jumps to the lineup on Home and opens the complete catalogue elsewhere. Follow with Explore, Parents & Teachers and EN / DE. On small screens keep language visible and put the links behind a labelled menu. The logo always returns home.
2. **The painted spread.** “Where shall we go today?” / “Wohin geht’s heute?” Follow with “Interactive apps for curious kids aged 5–10.” Use one link per scene encompassing artwork, app title, a short activity and the gold action. Preserve native link behavior. No carousel or timed reveal. All three destinations appear on first load in document order.
3. **Inside the apps.** Turn from midnight to warm paper. Lead with “Is a blue whale longer than a bus?” Show the actual Atlas comparison and reveal the answer, roughly two buses, in selectable text. Pair it with a second question about Saturn’s interior, then a Night Sky example about finding the North Star. Use the finished listing artwork as a visual introduction, as in the study. For each answer give the relevant raw screen room to be read and provide its own store link. On phones show one example at a time in normal vertical flow. Never require swiping to discover an app.
4. **For grown-ups.** Answer three questions in plain language. Can my child use it independently? What works offline? What data does it use? Keep claims specific to the app. Link to Parents & Teachers and app privacy sections. Place “Complex things, simply shown.” here as the brand promise.
5. **Try a little Atlas.** Feature one existing country, such as Japan, with the working locator map, a short observation and a link to the full web page. Keep the educational sample below the products. Rotate editorially at build time.
6. **Closing shelf and footer.** Use the actual rounded icons and app names alongside localized App Store badges. A quiet painted ridge closes the page. Include About, Support, Privacy, Legal, language and the existing sister sites. Remove the retired category navigation across the site.

## Three distinct product pages

Use a shared page order. Start with the unmodified icon, product name, an activity-led headline, one clear device image and the official localized App Store badge visible near the top. Follow with three demonstrations, a user-controlled screenshot gallery, device and language details, a concise permissions and support section, then a second badge and one related app. On small screens place the first badge before the large screenshot. Keep the gallery usable without JavaScript, with full-size links and descriptive captions. Enhance with arrow controls, a position indicator and a keyboard-accessible zoom view.

| App and opening line | Demonstrations in order | Visual signature and next step |
|---|---|---|
| **Atlas / Weltatlas** — “How big is the world?” | Spin the globe and find a place. Compare a whale with buses. Hear a story and collect a passport stamp. | Teal seas, ochre land, red sail. Use a passport stamp as a section divider. Link to the working web atlas. |
| **Space / Weltraum** — “What’s inside Saturn?” | Start at the solar system. Open Saturn’s cutaway. Try the Moon phase lab and discover the mission logbook. | Indigo, amber rings, red rocket. Follow a gently curving orbit between sections. Link to Night Sky for observing from Earth. |
| **Night Sky / Sternbilder** — “What can you see tonight?” | Choose a city. Preview the sky at 9 pm. Trace a constellation and open a star card. | Pine silhouettes, crescent, luminous gold lines. Explain optional camera and approximate location alongside the preset-city alternative. Link to Space for deeper science. |

Keep Space focused on how the universe works and Night Sky on what a family can observe from where they are. Show the difference through the first screenshot. Avoid duplicated constellation galleries.

## Artwork and interaction

- **Production illustration.** Use the installed 1024 px icon artwork as the color and composition reference. The study blends their edges with CSS. For the final spread, extend the gouache sky between scenes, preserve the paper grain and paint out seams. Keep boat, rings, moon and ridgeline intact. Deliver a common sky background plus independently framed scenes for responsive layouts. Preserve constellation geometry from the app for any instructional graphic. The decorative icon is not a star chart.
- **Palette.** Midnight #0B1C32, deep teal #103345, warm paper #FFF3DC, ink #10293E, star gold #FFCF77, terracotta #994525. Use ink on gold for actions, cream on midnight for titles. Put text over calm areas with stable contrast. Reserve red for small painted accents.
- **Type.** Test a locally hosted Fraunces semibold for storybook headings and Nunito Sans for copy, subject to font licensing and German glyph checks. Georgia and system sans are the study fallbacks. Use 18–20 px body text on wide screens, 16–18 px on phones, generous spacing and short lines. Keep all copy in HTML.
- **Layout.** Above 960 px use a continuous panorama with three equal destinations and a content width around 1200 px. At tablet widths keep three columns while German text fits. Switch to illustrated rows when it wraps too deeply, starting near 680 px. On phones allow the heading to occupy two lines. Keep art at about 42% and text at 58%. Test at 320 px and with enlarged text. Never shrink future apps into extra columns.
- **Motion.** On pointer hover or keyboard focus, light a short dotted route near the sailboat, trace the rocket path or connect stars over 350 ms. Use a steady gold focus ring. Touch gets the same information immediately. Reduced motion keeps the paths static. No autoplay audio, scrolling effects or perpetual star animations.
- **Growth.** Keep three curated scenes. From app four, add a visible “All apps” link with count beside the heading and a full shelf immediately beneath the spread. New apps need an icon, one signature illustration, one activity, three screens, metadata and translations. The original panorama can stay intact.

## Asset production list

Sources are relative to the sibling Explain my World Apps repository. Import only selected, cleared web assets. Keep the private repository and original high-resolution captures outside the published output.

| Source | Use |
|---|---|
| apps/{atlas,space,constellations}/*/Assets.xcassets/AppIcon.appiconset/AppIcon-1024.png | Three installed icons, hero references, product identity, share images. Internal key constellations maps to Night Sky. |
| marketing/appstore/ipad-13/ | Lead with 02_animal_scale. Use 01_world_globe, 03_read_and_listen and 04_explorer_passport on the product page. Keep 05_picture_quiz and 06_geography_layers in the gallery. |
| marketing/appstore-space/ipad-13/ | Lead with 02_planet_cutaway. Pair 01_solar_system, 03_science_labs and 05_space_logbook with feature text. Keep 04_stars_constellations and 06_picture_quiz as secondary examples. |
| Both sets under iphone-6.9/, ipad-13/ and mac/, including raw/ | Use finished compositions intact in the gallery. Use world.png, animal-scale.png, planet-card.png and moon-lab.png from raw/ for large readable demonstrations. Match the device to the available space. Never add a second bezel or crop baked-in headlines. |
| media/atlas/cutouts/blue-whale.webp and media/space/visuals/ | Use the whale beside the comparison and a matching planet illustration beside the lab after checking provenance. Keep photographic and detailed app art inside demonstrations so the painted cover stays coherent. |
| Night Sky capture brief | No dedicated listing set found under marketing. Capture a real phone and tablet view using a preset city, a fixed evening date and time, and no personal location. Capture the overview, lines on and off for the same constellation, the time control and an object detail. Save clean screens and compose localized listing panels with the same margins as Space. Do not substitute Space screens. |

The reviewed iPad sets have English headlines. For German, regenerate panels from German captures or use clean German screens with HTML captions. Verify app languages separately from website languages. Launch the website in English and German, keeping Traditional Chinese and Cantonese support in the content model for a later reviewed translation.

## Site map and migration

| Destination | English and German routes | Work |
|---|---|---|
| Home | /en/ · /de/ | Replace hero, editorial pillars and outdated calls to action. Keep root language selection and manual preference. |
| Catalogue | /en/apps/ · /de/apps/ | All titles, short descriptions and direct download links. No filters for three titles. |
| Product pages | /en/apps/{atlas,space,night-sky}/ · /de/apps/{weltatlas,weltraum,sternbilder}/ | Permanent marketing URLs distinct from educational pages. Use these as listing backlinks. |
| Explore | /en/explore/ · /de/entdecken/ | Bring together the Atlas hub, two dossiers and relevant history stories. Keep existing article URLs, update internal navigation and preserve inbound links. Keep archived material excluded. |
| Parents & Teachers | /en/parents-teachers/ · /de/eltern-lehrkraefte/ | Show a family activity and a short classroom activity per title. Map each to checked curriculum topics. Explain narration, languages, devices, purchasing and permissions where verified. |
| About and utility pages | Existing localized routes | Rewrite About around the method and MILIVON. Retain privacy anchors #atlas, #space, #constellations and #support. Refresh legal, support and 404 layouts. Keep these pages easy to read and print. |

## Build sequence and acceptance checks

Keep the existing static Python build and GitHub Pages deployment. Scope estimates assume one implementer with access to app builds and artwork. Allow roughly 9–13 working days, excluding external reviews or waiting for listing IDs.

1. **Inventory and content model · 1 day.** Snapshot current URLs, language pairs, anchors and assets. Extend _src/data/apps.json with stable key, localized slug, name, activity, device support, languages, store URL, privacy anchor, gallery entries, alt text and related content. Reconcile Atlas device claims across privacy and catalogue copy. Space currently points to ID 6845380141. Atlas has an empty URL and Night Sky needs an entry. Use live-product copy throughout. Make missing or mismatched URLs a publication check, never invent a listing or silently use “coming soon.”
2. **Art and capture · 2–3 days.** Finish the continuous sky and mobile crops. Export the three icon sizes, source the selected screenshots, capture Night Sky, and prepare language variants. Record source, crop, rights, locale and dimensions in a media manifest. Review all three subjects at phone size and with German copy before building the full site.
3. **Shared layout and homepage · 2 days.** Update build.py navigation, footer, language pairing and metadata. Replace both home sources under _src/pages/. Create reusable partials and shared style tokens, responsive images and visible focus states. Keep menu, gallery and animation enhancements small in assets/js/site.js. Check that viewing apps and following links still works with scripting disabled.
4. **Catalogue and product templates · 2–3 days.** Generate both catalogues and six product pages from the manifest. Add gallery navigation, verified badges, product-specific support and privacy links, canonical URLs, localized sharing images and accurate software metadata. Omit unverified prices, ratings and awards. Test a fourth fixture app locally, then remove it. No template edits should be needed to list it.
5. **Editorial and trust pages · 1–2 days.** Build Explore and Parents & Teachers in both languages. Refresh About, utility pages and article layouts. Update _src/tools/make_atlas.py once to emit the new product links and shared call to action. Regenerate the Atlas hub, seven continents and 30 country pages per language, preserving the existing map and policy notes. Never hand-edit generated country pages.
6. **Release review · 1–2 days.** Run python3 _src/tools/make_atlas.py followed by python3 build.py. Compare output to the route inventory. Crawl internal links and hashes, verify hreflang, language switching, sitemap, robots, root and 404. Test each store link on phone and desktop and confirm it opens the named product. Review the generated diff before publishing. Retain the previous built revision for rollback.

### Definition of done

- **Choice is clear.** In a short test, ask five parents to find an app for identifying stars tonight, then one for looking inside Saturn. Aim for at least four correct first choices for each task. Check that each can find a download in two taps from Home and locate privacy information without searching.
- **Every size works.** Review 320, 390, 768, 1024 and 1440 px, landscape phones, Safari and Chromium. At 200% zoom no text or controls clip. Check German labels and captions independently. No essential information lives only in a screenshot.
- **Accessible by default.** Verify keyboard order, skip link, focus return after zoom, VoiceOver labels, reduced motion, minimum 44 px touch targets and 4.5:1 normal text contrast. Decorative art has empty alt text. Written captions explain the learning action.
- **Fast enough on mobile.** Target at most 500 KB for first-view artwork and 1 MB initial transfer on a phone. Use responsive AVIF/WebP derivatives with declared dimensions, preload only the main visual, and lazy-load galleries. Aim for LCP under 2.5 seconds and CLS below 0.1 in a controlled mobile test. The self-contained study embeds images for portability and is excluded from production.
- **Privacy and accuracy.** Self-host fonts and media. No trackers, third-party embeds or automatic location requests. Validate per-app age, price, device, narration, offline, Family Sharing and privacy claims against release builds and listing metadata. Record referral results through available App Store reporting without adding website tracking.
