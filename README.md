# RUDI – Roboter für Unterstützung, Dialog und Interaktion

Erster Prototyp eines freundlichen Healthcare-Begleiters mit Reachy Mini
(Wireless).

RUDI führt einen kurzen **Daily Check-in** auf Deutsch durch: Begrüßung, Frage
nach dem Befinden, Erinnerung ans Trinken, Verabschiedung. Dazu macht der
Roboter kleine Gesten (Antennen, Kopf). Es gibt **keine individuellen
medizinischen Ratschläge**, nur vorgegebene, neutrale Sätze.

## Voraussetzungen

- Reachy Mini Wireless, eingeschaltet, im selben WLAN wie der Laptop
- Windows, VS Code, Python 3.12 (unterstützt: 3.10 bis 3.12)
- `uv` (Paketmanager), Git, Git LFS

## Installation (einmalig)

In PowerShell im Projektordner:

```powershell
# uv installieren (falls nicht vorhanden), danach Terminal neu öffnen
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

uv python install 3.12 --default
uv venv reachy_mini_env --python 3.12
.\reachy_mini_env\Scripts\activate
uv pip install -r requirements.txt
```

Die Version in `requirements.txt` muss zur Version auf dem Roboter passen
(aktuell 1.10.0). Bei einer Warnung "SDK and daemon versions do not match" beim
Start müssen beide angeglichen werden.

## Roboter vorbereiten (vor jedem Start)

1. Reachy Mini einschalten und warten, bis er hochgefahren ist.
2. In der Desktop-App auf **aktiv** stellen (im Standby bewegt er sich nicht).
3. Laptop im selben WLAN, Roboter frei und stabil hinstellen.
4. Prüfen: `http://reachy-mini.local:8000/docs` öffnet sich im Browser.

## Starten

Umgebung aktivieren (in jedem neuen Terminal):

```powershell
.\reachy_mini_env\Scripts\activate
```

```powershell
python main.py          # mit Roboter
python main.py --mock   # ohne Roboter: Gesten werden nur als Text angezeigt
```

## Dateien

| Datei                       | Aufgabe                                            |
| --------------------------- | -------------------------------------------------- |
| `main.py`                   | Startpunkt, wählt Roboter oder Mock                |
| `dialogue.py`               | Dialog und Ja/Nein-Erkennung, kennt keinen Roboter |
| `reachy_controller.py`      | Verbindung zum Roboter, Gesten, Mock-Version       |
| `hello.py`, `robot_test.py` | Verbindungstests                                   |
| `explore.py`                | Einzeltests: `move`, `audio`, `mic`, `camera`      |

## Bekannte Einschränkungen

- **Eingabe nur per Terminal**, Ausgabe als Text. Sprachausgabe und
  Spracherkennung sind nicht eingebaut.
- **Audio und Kamera** funktionierten bei unserem Windows-Laptop nicht
  (GStreamer-Fehler, kein Ton, kein Kamerabild). Die Doku nennt für entfernte
  Rechner derzeit nur Linux als voll unterstützt. Das Mikrofon lieferte ein
  Signal, vermutlich vom Laptop und nicht vom Roboter.
- Die Meldungen "No Reachy Mini Audio ... found" und "Failed loading NDI SDK"
  beim Start sind bekannt und haben die Bewegung nicht verhindert.
- Bei "Ja" hebt sich der Kopf (kein echtes Nicken).
- Nicht getestet am Roboter: Geste bei "Nein" und der Abbruch nach dreimal
  unklarer Antwort.

## Fehlersuche

| Problem                             | Prüfen                                                                                        |
| ----------------------------------- | --------------------------------------------------------------------------------------------- |
| Verbindung schlägt fehl             | Roboter an? Selbes WLAN? Uni-WLANs trennen Geräte oft, dann privates WLAN oder Hotspot testen |
| Skript läuft, nichts bewegt sich    | Roboter im Standby, in der Desktop-App auf aktiv stellen                                      |
| Warnung zu SDK/Daemon-Version       | Versionen angleichen (`uv pip list`, Desktop-App)                                             |
| `reachy_mini` nicht gefunden        | Virtuelle Umgebung aktivieren (`(reachy_mini_env)` vor der Zeile)                             |
| Skript-Ausführung gesperrt          | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`                                         |
| Kamera/Mikrofon/Audio ohne Funktion | Siehe Einschränkungen                                                                         |

## Nächste Schritte

- Automatische Tests für die Dialoglogik und manuelle Roboter-Checkliste
- Optional: Skript direkt auf dem Roboter ausführen (Audio und Kamera testen)
- Spätere Erweiterungen: Tic-Tac-Toe mit CNN
