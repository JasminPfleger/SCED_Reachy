"""Dialoglogik für den RUDI Daily Check-in.

Diese Datei kennt keinen Roboter. Eingabe, Ausgabe und Gesten werden von
außen übergeben. So lässt sich der Dialog ohne Roboter testen.
"""
import re

GREETING = "Hallo! Ich bin RUDI. Wie geht es dir heute?"
FEELING_REPLY = "Danke, dass du es mir erzählt hast!"
DRINK_QUESTION = "Hast du heute schon etwas getrunken?"
DRINK_YES = "Sehr gut! Denk daran, über den Tag verteilt regelmäßig zu trinken."
DRINK_NO = "Dann wäre jetzt vielleicht ein Glas Wasser eine gute Idee."
DRINK_UNCLEAR = 'Das habe ich nicht verstanden. Bitte antworte mit "Ja" oder "Nein".'
DRINK_SKIP = "Kein Problem, dann lassen wir das für heute."
GOODBYE = "Danke für das Gespräch! Bis bald."

YES_WORDS = {"ja", "j", "jap", "jep", "jawohl", "klar", "yes"}
NO_WORDS = {"nein", "n", "nö", "noe", "nee", "no"}

MAX_DRINK_ATTEMPTS = 3


def classify_yes_no(text):
    """Gibt "ja", "nein" oder None (unklar) zurück."""
    woerter = re.findall(r"\w+", (text or "").lower())
    if not woerter:
        return None
    if woerter[0] in YES_WORDS:
        return "ja"
    if woerter[0] in NO_WORDS or "nicht" in woerter:
        return "nein"
    return None


def run_checkin(ask, say, gesture=None):
    """Führt den Check-in einmal durch.

    ask(prompt)   -> Text vom Nutzer (z. B. input)
    say(text)     -> gibt RUDIs Text aus (z. B. print)
    gesture(name) -> optional, löst eine Roboter-Geste aus
    Rückgabe: {"getrunken": True | False | None}
    """
    if gesture is None:
        def gesture(name):
            pass

    def frage(prompt):
        try:
            return ask(prompt)
        except EOFError:
            return ""

    # 1. Begrüßung
    gesture("greet")
    say(GREETING)
    frage("Du: ")  # Antwort wird nicht ausgewertet, nur freundlich beantwortet
    gesture("happy")
    say(FEELING_REPLY)

    # 2. Trinken
    say(DRINK_QUESTION)
    getrunken = None
    for versuch in range(MAX_DRINK_ATTEMPTS):
        antwort = classify_yes_no(frage("Du (ja/nein): "))
        if antwort == "ja":
            getrunken = True
            gesture("yes")
            say(DRINK_YES)
            break
        if antwort == "nein":
            getrunken = False
            gesture("no")
            say(DRINK_NO)
            break
        if versuch < MAX_DRINK_ATTEMPTS - 1:
            say(DRINK_UNCLEAR)
    else:
        say(DRINK_SKIP)

    # 3. Verabschiedung
    gesture("goodbye")
    say(GOODBYE)
    return {"getrunken": getrunken}