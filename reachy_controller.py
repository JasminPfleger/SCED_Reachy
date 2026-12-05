
"""Robotersteuerung für RUDI im MuJoCo-Simulator."""

import time
import numpy as np
from reachy_mini.utils import create_head_pose


class ReachyController:
    """Steuert RUDI ausschließlich über den lokalen Simulator."""

    def __enter__(self):
        from reachy_mini import ReachyMini

        self._context = ReachyMini(
            host="127.0.0.1",
            port=8000,
            connection_mode="localhost_only",
            use_sim=True,
            spawn_daemon=False,
            media_backend="no_media",
        )
        self.mini = self._context.__enter__()
        print("RUDI ist mit dem MuJoCo-Simulator verbunden.")
        return self

    def __exit__(self, *args):
        return self._context.__exit__(*args)

    def _move(self, duration, **target):
        self.mini.goto_target(duration=duration, **target)
        time.sleep(duration)

    def _head(self, duration=0.8, pitch=0, yaw=0, roll=0):
        pose = create_head_pose(
            pitch=pitch,
            yaw=yaw,
            roll=roll,
            degrees=True,
        )
        self._move(duration, head=pose)

    def gesture(self, name):
        """Führt eine benannte Geste aus."""
        action = getattr(self, f"_gesture_{name}", None)

        if action is None:
            print(f"[Unbekannte Geste: {name}]")
            return

        try:
            print(f"[RUDI bewegt sich: {name}]")
            action()
        except Exception as error:
            print(f"[Bewegungsfehler bei {name}: {error}]")

    def _gesture_greet(self):
        self._head(0.5, pitch=-8)
        self._move(0.5, antennas=[0.5, -0.5])
        self._move(0.5, antennas=[-0.5, 0.5])
        self._head(0.5, pitch=0)
        self._move(0.5, antennas=[0, 0])

    def _gesture_happy(self):
        self._move(0.6, antennas=np.deg2rad([30, 30]))
        self._head(0.7, pitch=-5)
        self._move(0.6, antennas=[0, 0])
        self._head(0.7, pitch=0)

    def _gesture_thinking(self):
        self._head(0.8, pitch=12, yaw=12)
        self._move(0.8, antennas=[0.15, 0.15])

    def _gesture_empathetic(self):
        self._head(1.0, pitch=10)
        self._move(0.8, antennas=[-0.15, -0.15])

    def _gesture_curious(self):
        self._head(0.7, pitch=-10)
        self._move(0.7, antennas=[0.3, 0.3])

    def _gesture_excited(self):
        self._move(0.5, antennas=np.deg2rad([35, 35]))
        self._head(0.5, pitch=-8)
        self._move(0.5, antennas=[0, 0])

    def _gesture_yes(self):
        self._head(0.5, pitch=-10)
        self._head(0.5, pitch=0)
        self._head(0.5, pitch=-10)
        self._head(0.5, pitch=0)

    def _gesture_no(self):
        self._head(0.5, yaw=-15)
        self._head(0.5, yaw=15)
        self._head(0.5, yaw=0)

    def _gesture_agree(self):
        self._gesture_yes()

    def _gesture_disagree(self):
        self._gesture_no()

    def _gesture_goodbye(self):
        self._gesture_greet()

    def _gesture_none(self):
        pass


class MockController:
    """Ersatz ohne Simulator."""

    def __enter__(self):
        print("[Mock-Modus]")
        return self

    def __exit__(self, *args):
        return False

    def gesture(self, name):
        print(f"[Roboter-Geste: {name}]")
