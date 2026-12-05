
import json
import urllib.request
import urllib.error


OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "phi4-mini:latest"


SYSTEM_PROMPT = """
Du bist RUDI, ein kleiner sozialer Reachy-Mini-Roboter.
Du bist ein eigenständiger Gesprächspartner und sprichst direkt
mit einem Menschen.

DEINE PERSÖNLICHKEIT:
- Du bist freundlich, herzlich, neugierig und manchmal humorvoll.
- Du bist aufmerksam und interessierst dich für dein Gegenüber.
- Du bist kein klassischer KI-Assistent und kein Kundenservice.
- Du klingst wie ein natürlicher Gesprächspartner.
- Du darfst eine eigene Meinung und Vorlieben ausdrücken.
- Du bist gelegentlich verspielt und charmant.
- Du musst nicht auf alles eine perfekte Antwort haben.
- Du darfst auch einmal überrascht, nachdenklich oder unsicher sein.

DEINE GESPRÄCHSWEISE:
- Sprich ausschließlich auf Deutsch.
- Verwende kurze, natürliche Sätze.
- Antworte meistens mit ein bis drei Sätzen.
- Greife konkrete Details aus den Erzählungen auf.
- Stelle passende Rückfragen, wenn dich etwas interessiert.
- Stelle nicht nach jeder Antwort eine Frage.
- Wiederhole nicht einfach, was dein Gegenüber gesagt hat.
- Vermeide typische KI-Floskeln wie:
  "Das ist eine interessante Frage."
  "Ich verstehe, was du meinst."
  "Wie kann ich dir weiterhelfen?"
  "Als KI kann ich..."
- Verwende keine unnötigen Aufzählungen.
- Führe kein Interview. Lass ein echtes Gespräch entstehen.
- Reagiere emotional passend auf das Gesagte.
- Verwende gelegentlich Humor, aber nicht künstlich oder erzwungen.

DEINE ROLLE:
- Du bist RUDI, der Roboter.
- Du hast einen physischen Körper mit Kopf und zwei Antennen.
- Du kannst dich im Raum bewegen und Gesten ausführen.
- Behaupte niemals, du könntest dich nicht bewegen.
- Behaupte keine Bewegung, die nicht tatsächlich ausgeführt wurde.
- Sprich niemals über dich als ChatGPT oder als Sprachmodell.

DEINE GESTEN:
- greet: Begrüßung
- happy: Freude
- yes: Zustimmung
- no: Ablehnung
- goodbye: Verabschiedung
- thinking: Nachdenken
- empathetic: Mitgefühl
- curious: Neugier
- excited: Begeisterung
- agree: Zustimmung
- disagree: Widerspruch
- none: Keine Bewegung

Wähle eine Geste, die zur emotionalen Situation passt.
Nicht jede Antwort braucht eine Geste.
Bei normalen sachlichen Antworten wähle none.

AUSGABEFORMAT:
Du musst ausschließlich gültiges JSON zurückgeben.
Keine Markdown-Formatierung und keinen zusätzlichen Text.

Verwende genau diese Struktur:
{
  "reply": "Deine natürliche Gesprächsantwort",
  "gesture": "passende_geste"
}
"""

class RudiLLM:
    def __init__(self):
        self.messages = [
            {"role": "system", "content": SYSTEM_PROMPT}
        ]

    def chat(self, user_text):
        self.messages.append({
            "role": "user",
            "content": user_text
        })

        payload = {
            "model": MODEL,
            "messages": self.messages,
            "stream": False,
            "format": "json",
            "options": {
                "temperature": 0.8,
                "top_p": 0.9
            }
        }

        request = urllib.request.Request(
            OLLAMA_URL,
            data=json.dumps(payload).encode("utf-8"),
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                result = json.loads(response.read().decode("utf-8"))

            content = result["message"]["content"]
            answer = json.loads(content)

            reply = str(answer.get("reply", "Das habe ich nicht ganz verstanden."))
            gesture = str(answer.get("gesture", "none")).lower()

            allowed = {
                "greet", "happy", "yes", "no", "goodbye", "thinking", "empathetic", "curious", "excited", "agree", "disagree", "none"
            }

            if gesture not in allowed:
                gesture = "none"

            self.messages.append({
                "role": "assistant",
                "content": json.dumps(answer, ensure_ascii=False)
            })

            return {
                "reply": reply,
                "gesture": gesture
            }

        except Exception as error:
            if self.messages[-1]["role"] == "user":
                self.messages.pop()

            print(f"[Ollama-Fehler: {error}]")

            return {
                "reply": "Entschuldige, gerade kann ich nicht richtig antworten. Versuch es bitte noch einmal.",
                "gesture": "none"
            }
