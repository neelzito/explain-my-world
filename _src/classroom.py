"""Lesson metadata shared by the classroom directory and print generator."""
from typing import NamedTuple


class Lesson(NamedTuple):
    key: str
    image: str
    ages: tuple
    level: int
    minutes: int
    title: str
    aim: str
    prep: str
    follow_up: str
    url: str
    english_only: bool = False


LEVELS = {"en": ("Starter", "Explorer", "Challenge"), "de": ("Einstieg", "Entdecken", "Knifflig")}


def lessons(lang):
    def t(en, de):
        return de if lang == "de" else en
    pencil = t("A pencil.", "Ein Stift.")
    strip = t("A pencil and a strip of paper.", "Ein Stift und ein Papierstreifen.")
    return [
        Lesson("whale", "tools/blue-whale.webp", (5, 8), 0, 10,
               t("How long is a whale?", "Wie lang ist ein Wal?"),
               t("Measure one length with two different units.", "Miss eine Strecke mit zwei verschiedenen Einheiten."),
               strip, t("What changes if you use bicycles instead of buses?", "Was ändert sich, wenn ihr statt Bussen Fahrräder nehmt?"),
               "whale-bus", True),
        Lesson("dogs", "tools/great-dane.webp", (6, 9), 1, 10,
               t("Up to my shoulder", "Bis zur Schulter"),
               t("Compare three dogs from the ground to the shoulder.", "Vergleiche drei Hunde vom Boden bis zur Schulter."),
               pencil, t("Would sitting down change a dog's shoulder height?", "Was passiert mit der Schulterhöhe, wenn ein Hund sitzt?"),
               t("https://dogsizecomparison.com/", "https://dogsizecomparison.com/de/") + "#b=chihuahua:m,beagle:m,great-dane:m"),
        Lesson("giants", "tools/tyrannosaurus-rex.webp", (8, 10), 2, 15,
               t("Weighing a dinosaur", "Wie schwer war ein Dino?"),
               t("Read a range of possible weights.", "Lies ab, wie weit Gewichte auseinanderliegen können."),
               pencil, t("Draw a third range that overlaps both. Can we tell which animal was heaviest?", "Zeichnet einen dritten Bereich, der beide überlappt. Wer war am schwersten?"),
               "dinosaur-elephant", True),
        Lesson("planets", "planets/jupiter.png", (7, 10), 1, 10,
               t("A ruler made of Earths", "Die Erde als Lineal"),
               t("Measure straight across a planet through its centre.", "Miss gerade durch die Mitte eines Planeten."),
               strip, t("How many Earths would fit across Saturn without its rings?", "Wie viele Erden passen quer über Saturn ohne seine Ringe?"),
               t("/en/tools/planets/", "/de/tools/planeten/")),
        Lesson("height", "tools/giraffe.webp", (5, 8), 0, 10,
               t("How big am I?", "Wie groß bin ich?"),
               t("Compare your height with a giraffe on one scale.", "Vergleiche deine Größe mit der einer Giraffe."),
               t("A pencil and a strip of paper. A tape measure is optional. Use 120 cm if you prefer. Online, move the human height slider.",
                 "Ein Stift, ein Papierstreifen und bei Bedarf ein Maßband. Nutzt auf Wunsch 120 cm. Verschiebt online den Regler für die Körpergröße."),
               t("Would measuring in shoes change the giraffe’s height?", "Ändert sich die Größe der Giraffe, wenn du Schuhe anziehst?"),
               "https://animalsize.com/?a=giraffe&ref=human", True),
        Lesson("race", "tools/cheetah.webp", (7, 10), 2, 15,
               t("Animal Olympics", "Tierolympiade"),
               t("Predict a race result and compare top speeds.", "Tippe auf den Sieger und vergleiche Höchstgeschwindigkeiten."),
               t("A pencil. Cover the speed chart before asking for predictions.", "Ein Stift. Deckt die Grafik vor dem ersten Tipp ab."),
               t("What else would you need to predict a long race?", "Was müsstet ihr für ein Langstreckenrennen noch wissen?"),
               "greyhound-cheetah", True),
        Lesson("wolves", "tools/northwestern-wolf.webp", (8, 10), 1, 15,
               t("From wolves to dogs", "Vom Wolf zum Hund"),
               t("Explain how traits can change over generations.", "Erkläre, wie sich Merkmale über Generationen verändern."),
               t("A pencil. Read the three clues aloud in pairs.", "Ein Stift. Lest euch die drei Hinweise gegenseitig vor."),
               t("How is teaching a dog to sit different from breeding dogs?", "Was ist der Unterschied zwischen Hundetraining und Zucht?"),
               t("/en/knowledge/how-wolves-became-dogs/", "/de/wissen/wie-aus-woelfen-hunde-wurden/")),
        Lesson("habitats", "tools/emperor-penguin.webp", (5, 8), 0, 10,
               t("Animals around the world", "Tiere rund um die Welt"),
               t("Match three animals to places and habitats.", "Ordne drei Tiere ihren Lebensräumen zu."),
               t("A pencil. A world map is optional.", "Ein Stift. Wer mag, nimmt eine Weltkarte dazu."),
               t("Find Kenya on a map. Which animal could reach leaves high above the ground?", "Findet Kenia auf der Karte. Welches Tier kommt an hoch gelegene Blätter?"),
               t("/en/explore/atlas/", "/de/entdecken/atlas/")),
    ]
