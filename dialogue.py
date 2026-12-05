
"""Freies Gespräch mit RUDI über Ollama."""

from llm_client import RudiLLM


def run_checkin(ask, say, gesture=None):
    """Führt ein offenes Gespräch mit RUDI."""

    if gesture is None:
        gesture = lambda name: None

    rudi = RudiLLM()

    # RUDI begrüßt sein Gegenüber
    gesture("greet")
    say("Hallo! Schön, dass du da bist. Wie geht es dir?")

    while True:
        try:
            user_text = ask("Du: ").strip()
        except (EOFError, KeyboardInterrupt):
            say("Bis bald!")
            gesture("goodbye")
            break

        if not user_text:
            continue

        # Gespräch beenden
        if user_text.lower() in {
            "tschüss", "tschues", "ende", "exit", "quit", "auf wiedersehen"
        }:
            gesture("goodbye")
            say("Bis bald! Ich freue mich auf unser nächstes Gespräch.")
            break

        # KI-Antwort anfordern
        result = rudi.chat(user_text)

        # Antwort und Geste ausführen
        gesture(result["gesture"])
        say(result["reply"])
