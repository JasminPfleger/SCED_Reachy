"""Kleiner Verbindungstest für Reachy Mini (Wireless).

Start:  python robot_test.py
"""
from reachy_mini import ReachyMini



TROUBLESHOOTING = """
Verbindung zu Reachy Mini fehlgeschlagen. Bitte prüfen:
  1. Ist der Roboter eingeschaltet und vollständig hochgefahren?
  2. Ist der Roboter in der Desktop-App im AKTIVEN Modus (nicht Standby)?
     (Im Standby läuft das Skript ohne Fehler, aber nichts bewegt sich.)
  3. Sind Laptop und Roboter im selben WLAN?
     (Uni-WLANs trennen Geräte oft voneinander -> privates WLAN/Hotspot testen)
  4. Öffnet sich http://reachy-mini.local:8000/docs im Browser?
  5. Ist die virtuelle Umgebung aktiv? ((reachy_mini_env) vor der Eingabezeile)
  6. Haben SDK und Daemon dieselbe Version? (Warnung beim Start beachten)
"""


def main():
    try:
        with ReachyMini() as mini:
            print("Mit Reachy Mini verbunden!")
            print("Hinweis: Bewegt sich nichts, ist der Roboter evtl. im Standby.")
            print("Antennen bewegen...")
            mini.goto_target(antennas=[0.5, -0.5], duration=0.5)
            mini.goto_target(antennas=[-0.5, 0.5], duration=0.5)
            mini.goto_target(antennas=[0, 0], duration=0.5)

            print("Test erfolgreich.")
    except Exception as error:
        print(f"Fehler: {error}")
        print(TROUBLESHOOTING)


if __name__ == "__main__":
    main()