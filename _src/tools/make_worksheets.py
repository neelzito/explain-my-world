"""Generate individual A4 sheets and a five-page pack in each directory language.
Requires reportlab and Pillow with WebP support. Uses only repository assets.
"""
import json
from pathlib import Path
from PIL import Image
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "output/pdf"
DATA = json.loads((ROOT / "_src/data/labs.json").read_text())
W, H = A4
NAVY, TEAL, LINE, GOLD = map(HexColor, ["#10293e", "#096457", "#8ba6ae", "#ffcb69"])
KEYS = ["whale", "dogs", "giants", "planets"]
PICTURES = ["blue-whale", "great-dane", "tyrannosaurus-rex", "jupiter"]


def sheet_data(de):
    def t(en, german):
        return german if de else en
    def num(value):
        return f"{value:g}".replace(".", ",") if de else f"{value:g}"
    lengths = DATA["lengthCm"]
    whale, bus, car = (lengths[k] / 100 for k in ("blue-whale", "school-bus", "sedan"))
    heights = DATA["shoulderHeightCm"]
    rex, elephant = ([kg / 1000 for kg in DATA["weightKg"][k]] for k in ("tyrannosaurus-rex", "african-bush-elephant"))
    jupiter, earth = (DATA["planets"][k]["km"] for k in ("jupiter", "earth"))
    chihuahua = heights["chihuahua"]
    remaining = heights["beagle"] - 2 * chihuahua
    gap = rex[0] - elephant[1]
    if remaining <= 0 or gap <= 0 or whale <= 2 * bus:
        raise ValueError("Review worksheet questions after the measurements changed")
    return [
        (t("How long is a whale?", "Wie lang ist ein Wal?"),
         t("Measure one length with two different units.", "Miss eine Strecke mit zwei verschiedenen Einheiten."),
         [(t("Blue whale", "Blauwal"), whale), (t("School bus", "Schulbus"), bus), (t("Car", "Auto"), car)], "m",
         t("These are example lengths. The bars use the same scale.", "Das sind Beispiellängen. Die Balken haben denselben Maßstab."),
         [t("Guess how many buses would reach from the whale’s nose to its tail.", "Schätze, wie viele Busse von der Nase bis zur Schwanzflosse reichen."),
          t("Mark bus lengths on the whale bar. Do two buses reach the end? Draw what is missing.", "Zeichne Buslängen in den Walbalken. Reichen zwei Busse? Markiere das fehlende Stück."),
          t("Now use cars. Will you need more or fewer? Show someone why the whale has not changed.", "Nimm jetzt Autos. Brauchst du mehr oder weniger? Zeig, warum der Wal gleich lang bleibt.")],
         t(f"Two buses span {num(2*bus)} m. The whale is {num(whale-2*bus)} m longer. About {num(round(whale/car,1))} cars span the whale. Shorter units fit more times.",
           f"Zwei Busse sind {num(2*bus)} m lang. Der Wal ist {num(whale-2*bus)} m länger. Etwa {num(round(whale/car,1))} Autos ergeben eine Wallänge. Eine kürzere Einheit passt öfter hinein.")),
        (t("Up to my shoulder", "Bis zur Schulter"),
         t("Compare three dogs from the ground to the shoulder.", "Vergleiche drei Hunde vom Boden bis zur Schulter."),
         [("Chihuahua", heights["chihuahua"]), ("Beagle", heights["beagle"]), (t("Great Dane","Deutsche Dogge"), round(heights["great-dane"]))], "cm",
         t("Example male heights, rounded as in the tool. Individual dogs vary.", "Beispiele für Rüden, wie im Werkzeug gerundet. Jeder Hund ist anders."),
         [t("Circle the dog whose shoulder height falls between the other two.", "Kreise den Hund ein, dessen Schulterhöhe zwischen den anderen liegt."),
          t("Draw a marker at twice the Chihuahua’s height. Does it reach the Beagle’s shoulder?", "Markiere die doppelte Schulterhöhe des Chihuahuas. Erreicht sie die Schulter des Beagles?"),
          t("Draw two dogs with different ears. Mark the place you would measure on each dog. Why there?", "Zeichne zwei Hunde mit verschiedenen Ohren. Markiere bei beiden die Messstelle. Warum dort?")],
         t(f"The Beagle is in the middle. Twice {num(chihuahua)} cm is {num(2*chihuahua)} cm, still {num(remaining)} cm below the Beagle. Measuring at the shoulder keeps ears and head position out of the comparison.",
           f"Der Beagle liegt in der Mitte. Zweimal {num(chihuahua)} cm sind {num(2*chihuahua)} cm. Zum Beagle fehlen noch {num(remaining)} cm. An der Schulter spielen Ohren und Kopfhaltung keine Rolle.")),
        (t("Weighing a dinosaur", "Wie schwer war ein Dino?"),
         t("Read a range of possible weights.", "Lies ab, wie weit Gewichte auseinanderliegen können."),
         [("T. rex", rex), (t("African elephant","Afrikanischer Elefant"), elephant)], "t",
         t("The dark bars show example ranges in tonnes. Dinosaur weights are estimates.", "Die dunklen Balken zeigen Bereiche in Tonnen. Dinogewichte sind Schätzungen."),
         [t("Which animal has the higher weight range? Circle its name.", "Welches Tier hat den höheren Gewichtsbereich? Kreise den Namen ein."),
          t("Compare the lightest T. rex with the heaviest elephant on this chart. How big is the gap?", "Vergleiche den leichtesten T. rex mit dem schwersten Elefanten im Bild. Wie groß ist die Lücke?"),
          t("Why show a range instead of just one number? Tell a partner what a fossil cannot tell us directly.", "Warum zeigen wir einen Bereich? Erkläre, was man an einem Fossil nicht direkt ablesen kann.")],
         t(f"T. rex has the higher range. The gap is {num(rex[0])} minus {num(elephant[1])}, or {num(gap)} t. Animals differ. Fossils give clues about size, but we cannot weigh the living dinosaur.",
           f"T. rex liegt höher. Die Lücke beträgt {num(rex[0])} minus {num(elephant[1])}, also {num(gap)} t. Tiere sind verschieden. Fossilien zeigen uns die Größe, aber wir können den lebenden Dino nicht wiegen.")),
        (t("A ruler made of Earths", "Die Erde als Lineal"),
         t("Measure straight across a planet through its centre.", "Miss gerade durch die Mitte eines Planeten."),
         [(t("Earth", "Erde"), earth), ("Jupiter", jupiter)], "km",
         t("The bars show mean diameters. Use the short bar as a ruler.", "Die Balken zeigen mittlere Durchmesser. Nimm den kurzen als Lineal."),
         [t("Draw a circle. Draw a straight line through its centre from one edge to the other.", "Zeichne einen Kreis. Zieh eine Linie von Rand zu Rand durch die Mitte."),
          t("Copy the Earth bar onto a scrap of paper. Step it along the Jupiter bar. About how many steps fit?", "Übertrage den Erdbalken auf einen Papierstreifen. Wie oft passt er ungefähr in den Jupiterbalken?"),
          t("Would that many Earths fill all of Jupiter? Draw a row of circles inside a big circle to explain.", "Würden so viele Erden Jupiter ganz ausfüllen? Zeichne eine Reihe kleiner Kreise in einen großen Kreis.")],
         t(f"About {round(jupiter/earth)} Earth diameters fit across Jupiter. The row measures one line. There is still space above and below it. A diameter does not tell us the count by volume.",
           f"Etwa {round(jupiter/earth)} Erddurchmesser passen quer durch Jupiter. Die Reihe misst eine Strecke. Darüber und darunter bleibt Platz. Die Reihe zeigt nicht, wie viele Erden in den ganzen Jupiter passen."))
    ]


def draw(c, lang, page):
    de = lang == "de"
    def t(en, german):
        return german if de else en
    def label(x, y, value, size=12, font="Helvetica", color=NAVY):
        assert c.stringWidth(value, font, size) <= W - x - 32, value
        c.setFillColor(color)
        c.setFont(font, size)
        c.drawString(x, H-y, value)
    def paragraph(x, y, s, width, size=13):
        for line in simpleSplit(s, "Helvetica", size, width):
            label(x,y,line,size)
            y += size*1.35
        return y
    def line(x,y,end):
        c.setStrokeColor(LINE)
        c.setLineWidth(.65)
        c.line(x,H-y,end,H-y)
    def picture(i, x, y, w, h):
        key = PICTURES[i]
        path = "planets/jupiter.png" if i == 3 else f"tools/{key}.webp"
        with Image.open(ROOT / "assets" / path) as im:
            c.drawImage(ImageReader(im.convert("RGBA")),x,H-y-h,w,h,mask="auto",preserveAspectRatio=True)
    data = sheet_data(de)
    label(42,43,"Explain my World",16,"Times-Bold")
    label(412,42,t("EXPLORERS","ENTDECKER") + f"    /    0{page+1}",10,"Helvetica-Bold",TEAL)
    line(42,54,W-42)
    if page == 4:
        label(42,102,t("Notes for grown-ups","Hinweise für Erwachsene"),29,"Times-Bold")
        paragraph(42,131,t("Give out pages 1–4. Let children guess, point or draw before checking the figures together.",
                           "Verteilt die Seiten 1–4. Lasst die Kinder raten, zeigen oder zeichnen. Prüft die Zahlen anschließend zusammen."),490)
        for i,(title,_,_,_,_,_,key) in enumerate(data):
            y=211+i*139
            picture(i,42,y-12,80,68)
            label(142,y,title,19,"Times-Bold")
            assert paragraph(142,y+24,key,404,12.5)<y+115
    else:
        title, aim, values, units, note, tasks, _ = data[page]
        label(42,83,"Name",11,"Helvetica-Bold",TEAL)
        line(81,85,286)
        label(42,128,title,29,"Times-Bold")
        picture(page,420,65,136,82)
        label(42,158,aim,13)
        for r,(name, val) in enumerate(values):
            low,high = val if isinstance(val,list) else (0,val)
            top=max(x[-1] if isinstance(x,list) else x for _,x in values)
            y=197+r*(51 if len(values)==3 else 73)
            fmt=lambda v: f"{v:,}".replace(","," ").replace(".",",") if de else f"{v:,}"
            label(42,y,name,12,"Helvetica-Bold")
            label(433,y,(fmt(low)+"–" if low else "")+fmt(high)+" "+units,12,"Helvetica-Bold")
            x=42+510*low/top
            line(42,y+16,552)
            c.setFillColor(TEAL if low else GOLD)
            c.setStrokeColor(NAVY)
            c.rect(x,H-y-24,510*(high-low)/top,16,fill=1)
        label(42,349,note,11)
        for i,task in enumerate(tasks):
            y=390+i*126
            c.setFillColor(GOLD)
            c.circle(55,H-y+4,13,fill=1,stroke=0)
            label(51,y,str(i+1),13,"Helvetica-Bold")
            assert paragraph(80,y,task,469,13)<y+60
            line(80,y+65,552)
            line(80,y+96,552)
    line(42,776,552)
    url = f"www.explainmyworld.com/{lang}/tools/"
    label(42,796,url,11,"Helvetica-Bold",TEAL)
    c.linkURL("https://"+url,(42,H-802,274,H-781))
    label(360,796,t("Compare · Measure · Explain","Vergleichen · Messen · Erklären"),11)
    c.showPage()


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    for lang in ("en","de"):
        for key,pages in [("explorers",range(5))]+[(key,[i]) for i,key in enumerate(KEYS)]:
            c=canvas.Canvas(str(OUT/f"{key}-{lang}.pdf"),pagesize=A4,invariant=1)
            c.setTitle("Explain my World · "+key+" · "+lang)
            c.setAuthor("Explain my World")
            for page in pages:
                draw(c,lang,page)
            c.save()


if __name__=="__main__":
    main()
