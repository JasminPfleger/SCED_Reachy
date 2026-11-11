"""Robotersteuerung für RUDI: Verbindung und einfache Gesten."""
import time

import numpy as np


class ReachyController:
    """Echte Steuerung. Benutzung: with ReachyController() as robot: ..."""

    def __enter__(self):
        from reachy_mini import ReachyMini  # erst hier importieren

        self._context = ReachyMini(media_backend="no_media")
        self.mini = self._context.__enter__()
        print("Mit Reachy Mini verbunden.")
        return self

    def __exit__(self, *args):
        return self._context.__exit__(*args)

    def _move(self, dauer, **ziel):
        self.mini.goto_target(duration=dauer, **ziel)
        time.sleep(dauer)

    def gesture(self, name):
        """Löst eine Geste aus. Fehler stoppen den Dialog nicht."""
        try:
            aktion = getattr(self, f"_gesture_{name}", None)
            if aktion:
                aktion()
        except Exception as fehler:
            print(f"[Hinweis: Geste '{name}' fehlgeschlagen: {fehler}]")

    def _gesture_greet(self):
        self._move(0.5, antennas=[0.5, -0.5])
        self._move(0.5, antennas=[-0.5, 0.5])
        self._move(0.5, antennas=[0, 0])

    def _gesture_happy(self):
        self._move(0.8, antennas=np.deg2rad([30, 30]))
        self._move(0.8, antennas=[0, 0])

    def _gesture_yes(self):
        from reachy_mini.utils import create_head_pose

        self._move(1.0, head=create_head_pose(z=10, mm=True))
        self._move(1.0, head=create_head_pose(z=0, mm=True))

    def _gesture_no(self):
        self._move(0.8, antennas=[0.3, -0.3])
        self._move(0.8, antennas=[0, 0])

    def _gesture_goodbye(self):
        self._gesture_greet()


class MockController:
    """Ersatz ohne Roboter: gibt Gesten nur als Text aus."""

    def __enter__(self):
        print("[Mock-Modus: kein Roboter angeschlossen]")
        return self

    def __exit__(self, *args):
        return False

    def gesture(self, name):
        print(f"[Roboter-Geste: {name}]")