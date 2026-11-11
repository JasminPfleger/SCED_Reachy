"""Startpunkt für RUDI.

Mit Roboter:   python main.py
Ohne Roboter:  python main.py --mock
"""
import sys

from dialogue import run_checkin
from reachy_controller import MockController, ReachyController

HINWEIS = """
Verbindung zu Reachy Mini fehlgeschlagen. Bitte prüfen:
  1. Roboter eingeschaltet und hochgefahren?
  2. In der Desktop-App im AKTIVEN Modus (nicht Standby)?
  3. Laptop im selben WLAN wie der Roboter?
  4. Öffnet sich http://reachy-mini.local:8000/docs im Browser?
  5. Virtuelle Umgebung aktiv?
Zum Testen ohne Roboter: python main.py --mock
"""


def main():
    controller = MockController() if "--mock" in sys.argv else ReachyController()
    try:
        with controller as robot:
            run_checkin(ask=input, say=lambda text: print(f"RUDI: {text}"),
                        gesture=robot.gesture)
    except KeyboardInterrupt:
        print("\nAbgebrochen.")
    except Exception as fehler:
        print(f"Fehler: {fehler}")
        print(HINWEIS)


if __name__ == "__main__":
    main()