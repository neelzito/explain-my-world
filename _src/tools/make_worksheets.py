"""Generate individual A4 sheets and a ten-page pack in each directory language.
Requires reportlab and Pillow with WebP support. Uses only repository assets.
"""
import json
import sys
from pathlib import Path
from PIL import Image
from reportlab import rl_config
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.utils import ImageReader, simpleSplit
from reportlab.pdfgen import canvas

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "_src"))
from classroom import lessons, LEVELS

OUT = ROOT / "output/pdf"
DATA = json.loads((ROOT / "_src/data/labs.json").read_text())
W, H = A4
NAVY, TEAL, LINE, GOLD = map(HexColor, ["#10293e", "#096457", "#8ba6ae", "#ffcb69"])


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
    giraffe = DATA["giraffeHeightCm"]
    fast, dog = (DATA["topKmh"][k] for k in ("cheetah", "greyhound"))
    if not (480 <= giraffe < 600 and fast > dog):
        raise ValueError("Review height or race answers")
    return [
        ([(t("Blue whale", "Blauwal"), whale), (t("School bus", "Schulbus"), bus), (t("Car", "Auto"), car)], "m",
         t("These are example lengths. The bars use the same scale.", "Das sind Beispiellängen. Die Balken haben denselben Maßstab."),
         [t("Guess how many buses would reach from the whale’s nose to its tail.", "Schätze, wie viele Busse von der Nase bis zur Schwanzflosse reichen."),
          t("Mark bus lengths on the whale bar. Do two buses reach the end? Draw what is missing.", "Zeichne Buslängen in den Walbalken. Reichen zwei Busse? Markiere das fehlende Stück."),
          t("Now use cars. Will you need more or fewer? Show someone why the whale has not changed.", "Nimm jetzt Autos. Brauchst du mehr oder weniger? Zeig, warum der Wal gleich lang bleibt.")],
         t(f"Two buses span {num(2*bus)} m. The whale is {num(whale-2*bus)} m longer. About {num(round(whale/car,1))} cars span the whale. Shorter units fit more times.",
           f"Zwei Busse sind {num(2*bus)} m lang. Der Wal ist {num(whale-2*bus)} m länger. Etwa {num(round(whale/car,1))} Autos ergeben eine Wallänge. Eine kürzere Einheit passt öfter hinein.")),
        ([("Chihuahua", heights["chihuahua"]), ("Beagle", heights["beagle"]), (t("Great Dane","Deutsche Dogge"), round(heights["great-dane"]))], "cm",
         t("Example male heights, rounded as in the tool. Individual dogs vary.", "Beispiele für Rüden, wie im Werkzeug gerundet. Jeder Hund ist anders."),
         [t("Circle the dog whose shoulder height falls between the other two.", "Kreise den Hund ein, dessen Schulterhöhe zwischen den anderen liegt."),
          t("Draw a marker at twice the Chihuahua’s height. Does it reach the Beagle’s shoulder?", "Markiere die doppelte Schulterhöhe des Chihuahuas. Erreicht sie die Schulter des Beagles?"),
          t("Draw two dogs with different ears. Mark the place you would measure on each dog. Why there?", "Zeichne zwei Hunde mit verschiedenen Ohren. Markiere bei beiden die Messstelle. Warum dort?")],
         t(f"The Beagle is in the middle. Twice {num(chihuahua)} cm is {num(2*chihuahua)} cm, still {num(remaining)} cm below the Beagle. Measuring at the shoulder keeps ears and head position out of the comparison.",
           f"Der Beagle liegt in der Mitte. Zweimal {num(chihuahua)} cm sind {num(2*chihuahua)} cm. Zum Beagle fehlen noch {num(remaining)} cm. An der Schulter spielen Ohren und Kopfhaltung keine Rolle.")),
        ([("T. rex", rex), (t("African elephant","Afrikanischer Elefant"), elephant)], "t",
         t("The dark bars show example ranges in tonnes. Dinosaur weights are estimates.", "Die dunklen Balken zeigen Bereiche in Tonnen. Dinogewichte sind Schätzungen."),
         [t("Which animal has the higher weight range? Circle its name.", "Welches Tier hat den höheren Gewichtsbereich? Kreise den Namen ein."),
          t("Compare the lightest T. rex with the heaviest elephant on this chart. How big is the gap?", "Vergleiche den leichtesten T. rex mit dem schwersten Elefanten im Bild. Wie groß ist die Lücke?"),
          t("Why show a range instead of just one number? Tell a partner what a fossil cannot tell us directly.", "Warum zeigen wir einen Bereich? Erkläre, was man an einem Fossil nicht direkt ablesen kann.")],
         t(f"T. rex has the higher range. The gap is {num(rex[0])} minus {num(elephant[1])}, or {num(gap)} t. Animals differ. Fossils give clues about size, but we cannot weigh the living dinosaur.",
           f"T. rex liegt höher. Die Lücke beträgt {num(rex[0])} minus {num(elephant[1])}, also {num(gap)} t. Tiere sind verschieden. Fossilien zeigen uns die Größe, aber wir können den lebenden Dino nicht wiegen.")),
        ([(t("Earth", "Erde"), earth), ("Jupiter", jupiter)], "km",
         t("The bars show mean diameters. Use the short bar as a ruler.", "Die Balken zeigen mittlere Durchmesser. Nimm den kurzen als Lineal."),
         [t("Draw a circle. Draw a straight line through its centre from one edge to the other.", "Zeichne einen Kreis. Zieh eine Linie von Rand zu Rand durch die Mitte."),
          t("Copy the Earth bar onto a scrap of paper. Step it along the Jupiter bar. About how many steps fit?", "Übertrage den Erdbalken auf einen Papierstreifen. Wie oft passt er ungefähr in den Jupiterbalken?"),
          t("Would that many Earths fill all of Jupiter? Draw a row of circles inside a big circle to explain.", "Würden so viele Erden Jupiter ganz ausfüllen? Zeichne eine Reihe kleiner Kreise in einen großen Kreis.")],
         t(f"About {round(jupiter/earth)} Earth diameters fit across Jupiter. The row measures one line. There is still space above and below it. A diameter does not tell us the count by volume.",
           f"Etwa {round(jupiter/earth)} Erddurchmesser passen quer durch Jupiter. Die Reihe misst eine Strecke. Darüber und darunter bleibt Platz. Die Reihe zeigt nicht, wie viele Erden in den ganzen Jupiter passen.")),
        ([("Giraffe", giraffe), (t("Example child", "Beispielkind"), 120)], "cm",
         t("The marks are 50 cm apart. The giraffe is an example adult male.",
           "Zwischen zwei Strichen liegen 50 cm. Die Giraffe ist ein Beispiel für ein erwachsenes Männchen."),
         [t("Use your height or pretend you are 120 cm tall. Write or draw your height here.",
            "Nimm deine Größe oder stell dir vor, du bist 120 cm groß. Schreibe oder zeichne deine Größe auf."),
          t("Mark your height on the giraffe bar. Would two children of your height reach the top?",
            "Markiere deine Größe auf dem Giraffenbalken. Würde deine doppelte Größe bis zum Ende reichen?"),
          t("Copy the 120 cm bar onto a strip of paper. How many whole strips fit along the giraffe bar? Mark them.",
            "Übertrage den Balken für 120 cm auf einen Papierstreifen. Wie oft passt er ganz in den Giraffenbalken? Markiere es.")],
         t(f"At 120 cm, twice the height is 240 cm. Four strips cover 480 cm, leaving {giraffe-480} cm. Accept different personal answers. Children can use the example without sharing their height.",
           f"Bei 120 cm ist die doppelte Größe 240 cm. Vier Streifen ergeben 480 cm, es bleiben {giraffe-480} cm. Eigene Antworten variieren. Niemand muss seine Größe verraten.")),
        ([(t("Cheetah", "Gepard"), fast), ("Greyhound", dog)], "km/h",
         t("Cover the chart before you guess. These are top speeds for short bursts.",
           "Decke die Grafik vor dem Tippen ab. Die Tiere halten ihr Spitzentempo nur kurz."),
         [t("A Greyhound and a cheetah start together. Who will win a short sprint? Give a reason.",
            "Ein Greyhound und ein Gepard starten gleichzeitig. Wer gewinnt einen kurzen Sprint? Begründe deinen Tipp."),
          t("Uncover the chart. If both run at top speed, who wins? Find the difference between their speeds.",
            "Decke die Grafik auf. Wer gewinnt bei Höchsttempo? Berechne den Unterschied zwischen den Geschwindigkeiten."),
          t("Would the same chart tell us who wins a long race? Draw or explain what might change.",
            "Verrät die Grafik auch, wer auf einer langen Strecke gewinnt? Zeichne oder erkläre, was sich ändern könnte.")],
         t(f"The cheetah wins the model sprint by running {fast-dog} km/h faster. Accept any reasoned prediction. A longer race also depends on endurance, rest and how long each runner can keep up its speed.",
           f"Im Modell gewinnt der Gepard. Er ist {fast-dog} km/h schneller. Jeder begründete Tipp zählt. Bei langen Rennen spielen Ausdauer, Pausen und das länger mögliche Tempo eine Rolle.")),
        ([(t("A   Over many generations, more pups in the group tend to be calm near people.",
             "A   Nach vielen Generationen bleiben mehr Welpen der Gruppe in der Nähe von Menschen ruhig."), None),
          (t("B   Among ancient wolves, some are calmer near people than others.",
             "B   Manche der frühen Wölfe sind in der Nähe von Menschen ruhiger als andere."), None),
          (t("C   Calmer wolves near camps have more pups there. Some pups inherit this tendency.",
             "C   Ruhigere Wölfe am Lager haben dort mehr Junge. Einige erben diese Veranlagung."), None)], "clues",
         t("One possible story of domestication. Scientists are still piecing it together.",
           "Eine mögliche Geschichte der Domestikation. Viele Fragen sind noch offen."),
         [t("Put the three clues in time order. Write their letters or tell the story to a partner.",
            "Ordne die Hinweise nach der Zeit. Schreibe die Buchstaben auf oder erzähle die Geschichte."),
          t("Circle the clue about inheritance. What might a pup share with its parents?",
            "Kreise den Hinweis zur Vererbung ein. Was könnte ein Welpe mit seinen Eltern gemeinsam haben?"),
          t("Later, people chose dogs with useful traits to have pups. Which trait might help a herding dog? Why?",
            "Später wählten Menschen Hunde mit nützlichen Merkmalen für die Zucht aus. Was könnte einem Hütehund helfen? Warum?")],
         t("B, C, A. C describes inheritance. A tendency to stay calm can run in a family. Choosing attentive dogs as parents could make attention more common over generations. Training also matters.",
           "B, C, A. C beschreibt Vererbung. Ruhe kann in der Familie liegen. Wählt man aufmerksame Hunde zur Zucht, kann Aufmerksamkeit über Generationen häufiger werden. Auch Übung zählt.")),
        ([("Giraffe", "giraffe"), (t("Emperor penguin", "Kaiserpinguin"), "emperor-penguin"),
          (t("Red kangaroo", "Rotes Riesenkänguru"), "red-kangaroo")], "places",
         t("A long neck reaches leaves. Flippers help with swimming. Strong legs help with hopping.",
           "Ein langer Hals reicht an Blätter. Flossen helfen beim Schwimmen, starke Beine beim Hüpfen."),
         [t("Draw lines to match each animal to a place. Use the clues above.",
            "Verbinde jedes Tier mit einem Ort. Nutze die Tipps oben."),
          t("Choose one animal. Draw or name something in its habitat that helps it find food.",
            "Wähle ein Tier. Zeichne oder nenne etwas in seinem Lebensraum, das ihm bei der Futtersuche hilft."),
          t("Which place has sea ice? Explain how its animal moves in the water.",
            "Wo gibt es Meereis? Erkläre, wie sich das Tier dort im Wasser bewegt.")],
         t("Giraffe — African savanna, leaves in trees. Emperor penguin — Antarctica, flippers to swim for food in the sea. Red kangaroo — inland Australia, grasses. A habitat gives more clues than a continent alone.",
           "Giraffe — Savanne Afrikas, Blätter an Bäumen. Kaiserpinguin — Antarktis, schwimmt mit Flossen auf Nahrungssuche. Rotes Riesenkänguru — Inland Australiens, Gräser. Der Lebensraum sagt mehr aus als der Kontinent allein."))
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
    def picture(path, x, y, w, h):
        with Image.open(ROOT / "assets" / path) as im:
            c.drawImage(ImageReader(im.convert("RGBA")),x,H-y-h,w,h,mask="auto",preserveAspectRatio=True)
    items = lessons(lang)
    data = sheet_data(de)
    assert len(items) == len(data) == 8
    label(42,43,"Explain my World",16,"Times-Bold")
    label(412,42,t("EXPLORERS","ENTDECKER") + f"    /    {page+1:02}",10,"Helvetica-Bold",TEAL)
    line(42,54,W-42)
    if page >= 8:
        start = (page-8)*4
        label(42,102,t("Notes for grown-ups","Hinweise für Erwachsene"),29,"Times-Bold")
        paragraph(42,131,t("Give out pages 1–8. Invite children to guess, point or draw before you discuss their answers together.",
                           "Verteilt die Seiten 1–8. Lasst die Kinder raten, zeigen oder zeichnen. Besprecht danach gemeinsam die Antworten."),490)
        for i,item in enumerate(items[start:start+4]):
            title, key = item.title, data[start+i][-1]
            y=211+i*139
            picture(item.image,42,y-12,80,68)
            label(142,y,title,19,"Times-Bold")
            assert paragraph(142,y+24,key,404,12.5)<y+115
    else:
        item = items[page]
        values, units, note, tasks, _ = data[page]
        lo, hi = item.ages
        age = t(f"Ages {lo}–{hi}", f"{lo}–{hi} Jahre")
        label(42,104,f"{age}   /   {LEVELS[lang][item.level]}   /   {item.minutes} min",10,"Helvetica-Bold",TEAL)
        label(42,83,"Name",11,"Helvetica-Bold",TEAL)
        line(81,85,286)
        label(42,133,item.title,27,"Times-Bold")
        picture(item.image,435,65,118,78)
        label(42,158,item.aim,13)
        for r,(name, val) in enumerate(values):
            if units == "clues":
                y = 193+r*52
                assert paragraph(42,y,name,500,12.5) <= y+38
                line(42,y+29,552)
                continue
            if units == "places":
                y = 202+r*54
                picture(f"tools/{val}.webp",42,y-27,50,45)
                label(100,y,name,12,"Helvetica-Bold")
                places = [t("Antarctica · sea ice", "Antarktis · Meereis"),
                          t("Australia · dry grassland", "Australien · trockenes Grasland"),
                          t("Africa · savanna with trees", "Afrika · Savanne mit Bäumen")]
                label(351,y,places[r],12)
                for x in (247,338):
                    c.circle(x,H-y+4,3,fill=1)
                continue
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
            if item.key == "height" and r == 0:
                for cm in range(50,int(high),50):
                    x = 42 + 510*cm/top
                    c.line(x,H-y-24,x,H-y-5)
                    if cm%100 == 0:
                        label(x-10,y+38,str(cm),9)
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
    url = "www.explainmyworld.com/" + t("en/parents-teachers/", "de/eltern-lehrkraefte/")
    target = "#sheet-" + items[page].key if page < 8 else "#worksheets"
    label(42,796,url,11,"Helvetica-Bold",TEAL)
    c.linkURL("https://"+url+target,(42,H-802,320,H-781))
    label(360,796,t("Compare · Measure · Explain","Vergleichen · Messen · Erklären"),11)
    c.showPage()


def main():
    rl_config.useA85 = False
    OUT.mkdir(parents=True,exist_ok=True)
    for lang in ("en","de"):
        for key,pages in [("explorers",range(10))]+[(item.key,[i]) for i,item in enumerate(lessons(lang))]:
            c=canvas.Canvas(str(OUT/f"{key}-{lang}.pdf"),pagesize=A4,invariant=1)
            c.setTitle("Explain my World · "+key+" · "+lang)
            c.setAuthor("Explain my World")
            for page in pages:
                draw(c,lang,page)
            c.save()


if __name__=="__main__":
    main()
