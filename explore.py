"""Erkundungs-Tests für Reachy Mini.

Start (jeweils ein Test):
    python explore.py move      # Kopf, Körper, Antennen bewegen
    python explore.py audio     # Testton auf dem Roboter-Lautsprecher
    python explore.py mic       # 3 Sekunden Mikrofon aufnehmen
    python explore.py camera    # ein Kamerabild abrufen
"""
import sys
import time

import numpy as np
from reachy_mini import ReachyMini
from reachy_mini.utils import create_head_pose


def test_move():
    """Bewegung: Kopf heben, Körper leicht drehen, Antennen bewegen."""
    with ReachyMini(media_backend="no_media") as mini:
        print("Kopf 10 mm nach oben...")
        mini.goto_target(head=create_head_pose(z=10, mm=True), duration=2.0)
        time.sleep(2.5)

        print("Körper 15 Grad drehen, Antennen nach außen...")
        mini.goto_target(
            body_yaw=np.deg2rad(15),
            antennas=np.deg2rad([30, 30]),
            duration=2.0,
        )
        time.sleep(2.5)

        print("Zurück in die Ausgangsposition...")
        mini.goto_target(
            head=create_head_pose(z=0, mm=True),
            body_yaw=0,
            antennas=[0, 0],
            duration=2.0,
        )
        time.sleep(2.5)


def test_audio():
    """Audio-Ausgabe: 1 Sekunde Testton (440 Hz), leise."""
    with ReachyMini(media_backend="default") as mini:
        mini.media.start_playing()
        rate = mini.media.get_output_audio_samplerate()
        t = np.linspace(0, 1.0, int(rate), endpoint=False)
        ton = (0.2 * np.sin(2 * np.pi * 440 * t)).astype(np.float32)
        mini.media.push_audio_sample(ton.reshape(-1, 1))
        time.sleep(1.5)  # push_audio_sample wartet nicht auf das Ende
        mini.media.stop_playing()


def test_mic():
    """Mikrofon: 3 Sekunden aufnehmen und Pegel ausgeben."""
    with ReachyMini(media_backend="default") as mini:
        mini.media.start_recording()
        print("Bitte jetzt 3 Sekunden etwas sagen...")
        stuecke = []
        ende = time.time() + 3
        while time.time() < ende:
            probe = mini.media.get_audio_sample()
            if probe is not None and len(probe) > 0:
                stuecke.append(probe)
            time.sleep(0.05)
        mini.media.stop_recording()

        if not stuecke:
            print("Keine Audiodaten empfangen.")
            return
        daten = np.concatenate(stuecke)
        print(f"Empfangen: {len(daten)} Samples, Form {daten.shape}")
        pegel = float(np.max(np.abs(daten)))
        print(f"Höchster Pegel: {pegel:.4f}")
        if pegel < 0.001:
            print("WARNUNG: Fast nur Stille - keine brauchbare Aufnahme.")

def test_camera():
    """Kamera: ein Bild abrufen und Größe ausgeben."""
    with ReachyMini(media_backend="default") as mini:
        time.sleep(1)  # Kamera kurz anlaufen lassen
        frame = mini.media.get_frame()
        if frame is None:
            print("Kein Bild empfangen.")
            return
        print(f"Bild empfangen: Form {frame.shape}, Typ {frame.dtype}")
        try:
            import cv2
            cv2.imwrite("frame.jpg", frame)
            print("Bild gespeichert als frame.jpg")
        except ImportError:
            print("OpenCV nicht vorhanden - Bild wurde nicht gespeichert.")


TESTS = {
    "move": test_move,
    "audio": test_audio,
    "mic": test_mic,
    "camera": test_camera,
}


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in TESTS:
        print(__doc__)
        return
    name = sys.argv[1]
    print(f"--- Test: {name} ---")
    try:
        TESTS[name]()
        print(f"--- Test '{name}': kein Python-Fehler. "
              f"Bitte prüfen: Hat der Roboter wirklich reagiert? ---")
    except Exception as fehler:
        print(f"--- Test '{name}' FEHLGESCHLAGEN: {fehler} ---")


if __name__ == "__main__":
    main()