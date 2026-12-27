"""Interactive Amundsen vs. Scott (1911–1912) South Pole comparison tool."""
from html import escape
import json
from pathlib import Path

DATA = Path(__file__).parent / "data"
SPEC = json.loads((DATA / "south_pole.json").read_text(encoding="utf-8"))


def route(lang):
    return "/de/tools/suedpol/" if lang == "de" else "/en/tools/south-pole/"


def card(lang):
    de = lang == "de"
    svg = (
        '<svg aria-hidden="true" viewBox="0 0 240 120" width="220" height="110">'
        '<rect x="8" y="8" width="224" height="104" rx="14" fill="#c5dae5"/>'
        '<path d="M18 112 L18 42 Q80 56 120 44 Q165 36 222 52 L222 112 Z" fill="#f7f5ed"/>'
        '<path d="M52 24 Q120 38 188 26 L176 58 Q120 66 64 56 Z" fill="#ffffff" stroke="#8ca3b0" stroke-width="1"/>'
        '<path d="M74 26 C84 52 98 76 120 96" fill="none" stroke="#2b5f9e" stroke-width="3.5" stroke-linecap="round"/>'
        '<path d="M168 34 C154 58 138 78 120 96" fill="none" stroke="#5f7d24" stroke-width="3.5" stroke-linecap="round"/>'
        '<circle cx="74" cy="26" r="4.5" fill="#2b5f9e" stroke="#fff" stroke-width="1.5"/>'
        '<circle cx="168" cy="34" r="4.5" fill="#5f7d24" stroke="#fff" stroke-width="1.5"/>'
        '<circle cx="120" cy="96" r="5.5" fill="#ffcf77" stroke="#10293e" stroke-width="1.5"/>'
        '</svg>'
    )
    return f'''  <a class="tool-card" href="{route(lang)}">
    <div class="tool-art">{svg}</div>
    <span class="kicker">{"Entdecker" if de else "Explorers"}</span>
    <h2>{"Amundsen gegen Scott: Wer erreichte den Südpol zuerst?" if de else "Amundsen vs. Scott: Who reached the South Pole first?"}</h2>
    <p>{"Verfolge beide Routen auf der Antarktis-Karte und im Zeitstrahl Tag für Tag." if de else "Watch both 1911–1912 routes race across Antarctica on a synced map and timeline."}</p>
    <span class="gold">{"Expeditionen vergleichen" if de else "Compare both expeditions"} →</span>
  </a>'''


def render(lang):
    de = lang == "de"

    def t(en, german):
        return german if de else en

    payload = {
        "lang": lang,
        "primary": SPEC["primary"],
        "rival": SPEC["rival"],
        "landmarks": SPEC["landmarks"],
        "milestones": SPEC["milestones"],
        "land": SPEC["land"],
        "ice": SPEC["ice"],
    }
    data_json = json.dumps(payload, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")

    # Static, SEO-indexable head-to-head table
    table_rows = []
    for row in SPEC["rows"]:
        table_rows.append(
            f'<tr>'
            f'<th scope="row">{escape(row["label"][lang])}</th>'
            f'<td>{escape(row["primary"][lang])}</td>'
            f'<td>{escape(row["rival"][lang])}</td>'
            f'</tr>'
        )

    chips = []
    for m in SPEC["milestones"]:
        dot_cls = "sp-dot-a" if m["team"] == "primary" else "sp-dot-s"
        chips.append(
            f'<button type="button" class="sp-chip" data-date="{escape(m["date"])}">'
            f'<span class="{dot_cls}" aria-hidden="true"></span>'
            f'{escape(m["short"][lang])} · {escape(m["label"][lang])}</button>'
        )

    sources_html = "".join(
        f'<li><a href="{escape(s["url"])}">{escape(s["title"])}</a></li>' if s.get("url") else f'<li>{escape(s["title"])}</li>'
        for s in SPEC["sources"]
    )

    app_url = "/de/apps/entdecker/" if de else "/en/apps/explorers/"
    hub_url = "/de/entdecken/polarforscher/" if de else "/en/explore/polar-explorers/"
    poles_url = "/de/entdecken/arktis-und-antarktis/" if de else "/en/explore/arctic-vs-antarctica/"

    return f'''<section class="night sp">
  <div class="wrap">
    <a class="sp-back" href="/{lang}/tools/">← {t("All tools", "Alle Werkzeuge")}</a>
    <h1>{escape(SPEC["title"][lang])}</h1>
    <p class="sp-sub">{escape(SPEC["subtitle"][lang])}</p>
    <p class="sp-lead">{escape(SPEC["summary"][lang])}</p>

    <div class="sp-live" hidden>
      <div class="sp-card sp-controls">
        <div class="sp-bar">
          <button type="button" class="sp-play" aria-label="{t("Play race", "Rennen abspielen")}">▶</button>
          <div class="sp-datebox">
            <strong class="sp-date">14 December 1911</strong>
            <span class="sp-day"></span>
          </div>
          <div class="sp-legend" aria-hidden="true">
            <span><i class="sp-dot-a"></i>{escape(SPEC["primary"]["name"][lang])}</span>
            <span><i class="sp-dot-s"></i>{escape(SPEC["rival"]["name"][lang])}</span>
          </div>
        </div>
        <input class="sp-slider" type="range" min="0" max="160" value="55" step="1"
               aria-label="{t("Expedition date", "Datum der Expedition")}">
        <div class="sp-chips">{"".join(chips)}</div>
        <div class="sp-status-grid">
          <div class="sp-status sp-status-a" aria-live="polite">
            <span class="sp-who"><i class="sp-dot-a"></i>{escape(SPEC["primary"]["name"][lang])}</span>
            <strong class="sp-stat-a"></strong>
            <p class="sp-ev-a"></p>
          </div>
          <div class="sp-status sp-status-s" aria-live="polite">
            <span class="sp-who"><i class="sp-dot-s"></i>{escape(SPEC["rival"]["name"][lang])}</span>
            <strong class="sp-stat-s"></strong>
            <p class="sp-ev-s"></p>
          </div>
        </div>
      </div>

      <div class="sp-visuals">
        <div class="sp-card">
          <h2>{t("Two routes across Antarctica", "Zwei Wege durch die Antarktis")}</h2>
          <p class="sp-hint">{t("Ross Ice Shelf at top · South Pole (90°S) at bottom", "Ross-Schelfeis oben · Südpol (90°S) unten")}</p>
          <svg class="sp-map" viewBox="0 0 520 420" role="img"
               aria-label="{t("Map comparing Amundsen's route from Bay of Whales and Scott's route from Cape Evans to the South Pole", "Karte mit Amundsens Route ab der Bucht der Wale und Scotts Route ab Kap Evans zum Südpol")}"></svg>
        </div>

        <div class="sp-card">
          <h2>{t("Latitude vs. time", "Breitengrad über Zeit")}</h2>
          <p class="sp-hint">{t("Click or drag across the chart to move both teams together", "Klicke oder ziehe über das Diagramm, um beide Teams gleichzeitig zu bewegen")}</p>
          <svg class="sp-chart" viewBox="0 0 520 340" role="img"
               aria-label="{t("Latitude versus time race graph comparing Amundsen and Scott from October 1911 to March 1912", "Breitengrad-Zeit-Diagramm von Amundsen und Scott von Oktober 1911 bis März 1912")}"></svg>
        </div>
      </div>
    </div>

    <noscript>
      <p class="sp-noscript">{t(
          "Roald Amundsen set out from the Bay of Whales (78°38′S) on 20 October 1911 with 52 sled dogs and reached the South Pole on 14 December 1911, returning safely in 99 days. Robert Falcon Scott set out from Cape Evans (77°38′S) on 1 November 1911 and reached the Pole 34 days later on 17 January 1912. Enable JavaScript to scrub both routes on the map and timeline.",
          "Roald Amundsen brach am 20. Oktober 1911 mit 52 Schlittenhunden von der Bucht der Wale (78°38′S) auf, erreichte am 14. Dezember 1911 den Südpol und kehrte nach 99 Tagen sicher zurück. Robert Falcon Scott startete am 1. November 1911 am Kap Evans (77°38′S) und erreichte den Pol 34 Tage später am 17. Januar 1912. Aktiviere JavaScript für die interaktive Karte und den Zeitstrahl."
      )}</p>
    </noscript>
  </div>
</section>

<section class="cream sp-guide">
  <div class="wrap-narrow">
    <h2>{t("Facts & figures side by side", "Zahlen & Fakten im direkten Vergleich")}</h2>
    <p>{t(
        "Both five-man teams reached 90° South during the same Antarctic summer, yet their plans, transport and outcomes could hardly have been more different.",
        "Beide Fünfer-Teams erreichten im selben antarktischen Sommer 90° Süd – und doch hätten ihre Pläne, ihre Ausrüstung und der Ausgang kaum verschiedener sein können."
    )}</p>

    <div class="sp-table-wrap">
      <table class="sp-table">
        <thead>
          <tr>
            <th scope="col">{t("Category", "Merkmal")}</th>
            <th scope="col" class="sp-col-a">{escape(SPEC["primary"]["name"][lang])}</th>
            <th scope="col" class="sp-col-s">{escape(SPEC["rival"]["name"][lang])}</th>
          </tr>
        </thead>
        <tbody>
          {"".join(table_rows)}
        </tbody>
      </table>
    </div>

    <figure class="sp-photo">
      <img src="/assets/explorers/scott-tent-800.webp" width="800" height="585" loading="lazy"
           alt="{t("Robert Scott, Henry Bowers, Edward Wilson and Edgar Evans standing beside Amundsen's tent at the South Pole in January 1912", "Robert Scott, Henry Bowers, Edward Wilson und Edgar Evans im Januar 1912 neben Amundsens Zelt am Südpol")}">
      <figcaption>{t(
          "18 January 1912: Scott's team discovers Amundsen's small black tent (Polheim) and Norwegian flag waiting at the South Pole. Photo: Lawrence Oates / Public domain.",
          "18. Januar 1912: Scotts Mannschaft entdeckt Amundsens kleines Zelt (Polheim) und die norwegische Flagge am Südpol. Foto: Lawrence Oates / Gemeinfrei."
      )}</figcaption>
    </figure>

    <h2>{t("Why did Amundsen arrive 34 days ahead?", "Warum kam Amundsen 34 Tage früher an?")}</h2>
    <ul class="sp-points">
      <li><strong>{t("A 100 km head start:", "100 km näher am Pol:")}</strong> {t("Amundsen built Framheim at the Bay of Whales (78°38′S), about 100 kilometres closer to the South Pole than Scott's base at Cape Evans (77°38′S).", "Amundsen baute Framheim in der Bucht der Wale (78°38′S) – rund 100 Kilometer näher am Südpol als Scotts Basis am Kap Evans (77°38′S).")}</li>
      <li><strong>{t("One proven system vs. four:", "Ein bewährtes System statt vier:")}</strong> {t("Amundsen relied exclusively on skilled skiers and 97 Greenland sled dogs. Scott split his transport across 33 dogs, 19 Siberian ponies, 3 early motor sledges and man-hauling — when the motors broke down and the ponies could not cope with the cold, the men had to pull heavy sledges by hand.", "Amundsen setzte ganz auf erfahrene Skiläufer und 97 Schlittenhunde. Scott teilte den Transport auf 33 Hunde, 19 sibirische Ponys, 3 frühe Motorschlitten und das Ziehen von Hand auf – als Motoren ausfielen und Ponys die Kälte nicht überstanden, mussten die Männer ihre schweren Schlitten selbst ziehen.")}</li>
      <li><strong>{t("Three tonnes of well-marked food depots:", "Drei Tonnen gut markierte Vorräte:")}</strong> {t("Amundsen cached 3 tonnes of supplies in three depots marked by wide lines of flags and 150 snow beacon towers so his team could never miss them in fog. Scott's One Ton Depot lay 18 kilometres north of his final tent.", "Amundsen legte 3 Tonnen Vorräte in drei Depots an und markierte sie mit Fahnenreihen und 150 Schneetürmen. Scotts One Ton Depot lag am Ende nur 18 Kilometer nördlich seines letzten Zelts.")}</li>
      <li><strong>{t("A focused Pole sprint vs. a major science mission:", "Schlanke Pol-Expedition vs. große Forschungsreise:")}</strong> {t("Scott's 65-man expedition included 12 scientists. Even on their desperate march back, Scott's five men refused to drop 16 kg of Glossopteris leaf fossils that later helped prove Antarctica was once warm and forested.", "Zu Scotts 65-köpfiger Expedition gehörten 12 Wissenschaftler. Selbst auf dem verzweifelten Rückweg warfen Scotts Männer ihre 16 kg schweren Blattfossilien nicht weg – sie halfen später zu beweisen, dass die Antarktis einst grün war.")}</li>
    </ul>

    <aside class="app-cta">
      <img class="app-cta-icon" src="/assets/worlds/explorers-160.webp" alt="">
      <div>
        <small>{t("Explain my World: Explorers · Coming soon for iPad, iPhone and Mac", "Explain my World: Entdecker · Bald für iPad, iPhone und Mac")}</small>
        <h2>{t("Follow the full narrated expeditions in the app", "Erlebe alle Expeditionen als interaktive Geschichte in der App")}</h2>
        <p>{t("Explore Nansen's Fram, Amundsen's South Pole run and Shackleton's Endurance with archival photos, spoken narration, polar night simulations and hands-on challenges. No ads, no tracking, works offline.", "Entdecke Nansens Fram, Amundsens Südpol-Expedition und Shackletons Endurance mit echten Archivfotos, Vorlesestimme, Polarnacht-Karten und kleinen Experimenten. Ohne Werbung, ohne Tracking, offline nutzbar.")}</p>
        <a class="btn btn-primary" href="{app_url}">{t("Preview the Explorers app", "Zur Entdecker-App")} →</a>
      </div>
    </aside>

    <div class="sp-more-links">
      <a class="textlink" href="{hub_url}">{t("Compare Nansen, Amundsen & Shackleton fact files", "Alle drei Polarexpeditionen im Fakten-Überblick")} →</a>
      <a class="textlink" href="{poles_url}">{t("Arctic vs. Antarctica: The ends of the Earth", "Arktis und Antarktis: Die Enden der Erde")} →</a>
    </div>

    <details class="sp-sources">
      <summary>{t("Sources & last checked", "Quellen & Stand")}</summary>
      <ol>{sources_html}</ol>
      <p>{t("Antarctic coastlines adapted from Natural Earth. Checked December 2026.", "Küstenlinien nach Natural Earth. Geprüft im Dezember 2026.")}</p>
    </details>
  </div>
</section>
<script id="south-pole-data" type="application/json">{data_json}</script>'''


EXPEDITIONS = json.loads((DATA / "polar_explorers.json").read_text(encoding="utf-8"))

EXPEDITION_BLURBS = {
    "nansen-fram": {
        "en": (
            "Arctic Ocean · 86°14′N",
            "Instead of fighting Arctic pack ice, Fridtjof Nansen built a rounded wooden hull designed to lift up when the floes closed in — letting the polar current carry the Fram across the top of the world.",
            "The Fram frozen into the Arctic pack ice, 1894. Photo: Fridtjof Nansen / National Library of Norway.",
        ),
        "de": (
            "Nordpolarmeer · 86°14′N",
            "Statt gegen das arktische Packeis anzukämpfen, ließ Fridtjof Nansen einen abgerundeten Holzrumpf bauen, der vom Eis nach oben gedrückt wurde – so trug die Strömung die Fram quer durch die Arktis.",
            "Die Fram im arktischen Packeis eingefroren, 1894. Foto: Fridtjof Nansen / Norwegische Nationalbibliothek.",
        ),
    },
    "amundsen-south-pole": {
        "en": (
            "Antarctica · 90°00′S",
            "Borrowing Nansen's own Fram, Roald Amundsen kept his destination secret until Madeira, then set up Framheim on the Ross Ice Shelf and reached the South Pole in a 99-day round trip with skis and Greenland dogs.",
            "Amundsen's team saluting the Norwegian flag at the South Pole, December 1911. Photo: Olav Bjaaland / National Library of Norway.",
        ),
        "de": (
            "Antarktis · 90°00′S",
            "Mit Nansens eigenem Schiff Fram hielt Roald Amundsen sein Ziel bis Madeira geheim, errichtete Framheim auf dem Ross-Schelfeis und erreichte den Südpol auf Skiern mit Grönlandhunden in 99 Tagen hin und zurück.",
            "Amundsens Mannschaft am Südpol vor der norwegischen Flagge, Dezember 1911. Foto: Olav Bjaaland / Norwegische Nationalbibliothek.",
        ),
    },
    "shackleton-endurance": {
        "en": (
            "Weddell Sea & South Georgia · 77°00′S",
            "When pack ice trapped and crushed the Endurance in 1915, Ernest Shackleton turned a failed crossing into one of history's greatest rescues — sailing a 6.8-metre lifeboat 1,300 kilometres across stormy seas to bring all 28 men home alive.",
            "The Endurance locked in Weddell Sea pack ice at night, 1915. Photo: Frank Hurley / Public domain.",
        ),
        "de": (
            "Weddellmeer & Südgeorgien · 77°00′S",
            "Als Packeis die Endurance 1915 einschloss und zerdrückte, machte Ernest Shackleton aus einer gescheiterten Durchquerung eine der berühmtesten Rettungen der Geschichte – und brachte alle 28 Männer lebend heim.",
            "Die Endurance bei Nacht im Packeis des Weddellmeers, 1915. Foto: Frank Hurley / Gemeinfrei.",
        ),
    },
}


def explorers_hub(lang):
    de = lang == "de"

    def t(en, german):
        return german if de else en

    # Comparison overview table across all 3 expeditions
    fact_ids = ["ship", "ice", "crew", "animals", "cargo", "duration"]
    fact_labels = {f["id"]: f["label"][lang] for f in EXPEDITIONS[0]["facts"]}
    fact_labels["ice"] = t("On ice & boats", "Auf Eis & Booten")
    fact_labels["ship"] = t("By ship", "Per Schiff")

    table_rows = []
    for fid in fact_ids:
        cells = []
        for exp in EXPEDITIONS:
            f = next(x for x in exp["facts"] if x["id"] == fid)
            cells.append(f'<td><strong>{escape(f["value"][lang])}</strong><br><small>{escape(f["detail"][lang])}</small></td>')
        table_rows.append(f'<tr><th scope="row">{escape(fact_labels[fid])}</th>{"".join(cells)}</tr>')

    cards_html = []
    for exp in EXPEDITIONS:
        kicker, blurb, caption = EXPEDITION_BLURBS[exp["id"]][lang]
        tiles = "".join(
            f'<div class="exp-tile"><span>{escape(f["label"][lang])}</span>'
            f'<strong>{escape(f["value"][lang])}</strong>'
            f'<small>{escape(f["detail"][lang])}</small></div>'
            for f in exp["facts"]
        )
        extra_link = ""
        if exp["id"] == "amundsen-south-pole":
            extra_link = f'<p class="exp-inline-link"><a class="textlink" href="{route(lang)}">{t("Compare Amundsen vs. Scott on the interactive map & timeline", "Amundsen gegen Scott auf Karte & Zeitstrahl vergleichen")} →</a></p>'
        dur = {"nansen-fram": "39s", "amundsen-south-pole": "35s", "shackleton-endurance": "38s"}.get(exp["id"], "35s")
        video_src = f'/assets/explorers/videos/{exp["id"]}.mp4'
        poster_src = f'/assets/explorers/videos/{exp["id"]}-poster.webp'
        trailer_cta = (
            f'<p class="exp-trailer-row">'
            f'<a class="exp-trailer-btn" href="{video_src}" '
            f'data-reel-src="{video_src}" data-reel-poster="{poster_src}" '
            f'data-reel-title="{escape(exp["title"][lang])}">'
            f'<span aria-hidden="true">▶</span> '
            f'{t(f"Watch {dur} journey preview", f"Reise-Vorschau ansehen ({dur})")}</a></p>'
        )
        cards_html.append(f'''<article class="exp-card" id="{escape(exp["id"])}">
  <figure class="exp-fig">
    <img src="{escape(exp["photo"])}" width="800" height="560" loading="lazy" alt="{escape(exp["title"][lang])}">
    <figcaption>{escape(caption)}</figcaption>
  </figure>
  <div class="exp-body">
    <span class="kicker">{escape(kicker)}</span>
    <h2>{escape(exp["title"][lang])}</h2>
    <p>{escape(blurb)}</p>
    <div class="exp-facts">{tiles}</div>
    {trailer_cta}
    {extra_link}
  </div>
</article>''')

    app_url = "/de/apps/entdecker/" if de else "/en/apps/explorers/"
    poles_url = "/de/entdecken/arktis-und-antarktis/" if de else "/en/explore/arctic-vs-antarctica/"

    return f'''<section class="night intro">
  <span class="kicker">{t("Polar History · Fact Files", "Polargeschichte · Fakten")}</span>
  <h1>{t("Polar Explorers: Nansen, Amundsen & Shackleton", "Polarforscher: Nansen, Amundsen & Shackleton")}</h1>
  <p>{t("Three real expeditions to the ends of the Earth — compared by distance, crew, sled dogs, supplies and time in the ice.", "Drei echte Expeditionen an die Enden der Erde – im Vergleich nach Strecke, Mannschaft, Schlittenhunden, Vorräten und Zeit im Eis.")}</p>
</section>

<section class="cream sp-guide">
  <div class="wrap">
    <div class="exp-section-head">
      <h2>{t("Three expeditions at a glance", "Drei Expeditionen auf einen Blick")}</h2>
      <p>{t("Every figure below is checked against the explorers' own published accounts — Nansen's Farthest North (1897), Amundsen's The South Pole (1912) and Shackleton's South (1919).", "Alle Angaben stammen direkt aus den Originalberichten – Nansens In Nacht und Eis (1897), Amundsens Die Eroberung des Südpols (1912) und Shackletons South (1919).")}</p>
    </div>

    <div class="sp-table-wrap">
      <table class="sp-table">
        <thead>
          <tr>
            <th scope="col">{t("Fact", "Fakt")}</th>
            <th scope="col">Nansen (1893–1896)</th>
            <th scope="col">Amundsen (1910–1912)</th>
            <th scope="col">Shackleton (1914–1917)</th>
          </tr>
        </thead>
        <tbody>
          {"".join(table_rows)}
        </tbody>
      </table>
    </div>

    <div class="exp-cards">
      {"".join(cards_html)}
    </div>

    <dialog class="reel-viewer" aria-label="{t("Journey preview video", "Reise-Vorschau")}">
      <button type="button" data-close aria-label="{t("Close", "Schließen")}">×</button>
      <video controls playsinline preload="none" width="720" height="1280"></video>
      <p class="reel-viewer-title"></p>
    </dialog>

    <div class="wrap-narrow" style="padding-inline:0;margin-top:36px">
      <aside class="app-cta">
        <img class="app-cta-icon" src="/assets/worlds/explorers-160.webp" alt="">
        <div>
          <small>{t("Explain my World: Explorers · Coming soon for iPad, iPhone and Mac", "Explain my World: Entdecker · Bald für iPad, iPhone und Mac")}</small>
          <h2>{t("Step inside all three journeys", "Erlebe alle drei Reisen in der App")}</h2>
          <p>{t("The Explorers app brings 30 narrated stops, 100+ archival photographs, interactive polar night maps and 21 hands-on activities — with Nansen's complete Fram journey and The Ends of the Earth guide free.", "Die Entdecker-App bietet 30 vorgelesene Stationen, über 100 Archivfotos, interaktive Polarnacht-Karten und 21 kleine Experimente – Nansens komplette Fram-Reise und der Pol-Führer sind kostenlos.")}</p>
          <a class="btn btn-primary" href="{app_url}">{t("Preview the Explorers app", "Zur Entdecker-App")} →</a>
        </div>
      </aside>

      <div class="sp-more-links">
        <a class="textlink" href="{route(lang)}">{t("Interactive tool: Amundsen vs. Scott (1911–1912)", "Interaktiver Vergleich: Amundsen gegen Scott (1911–1912)")} →</a>
        <a class="textlink" href="{poles_url}">{t("Arctic vs. Antarctica: The ends of the Earth", "Arktis und Antarktis: Die Enden der Erde")} →</a>
      </div>
    </div>
  </div>
</section>'''

