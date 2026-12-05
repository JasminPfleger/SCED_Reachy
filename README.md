# RUDI – Social Reachy Mini Robot

## Projektbeschreibung

RUDI ist ein sozialer Roboter auf Basis des Reachy Mini. Er soll durch natürliche Gespräche, empathische Antworten und passende Bewegungen mit Menschen interagieren.

Die Entwicklung und Tests erfolgen ausschließlich in der **MuJoCo-Simulation**. Ein physischer Roboter wird nicht verwendet.

## Funktionen

- Freies textbasiertes Gespräch auf Deutsch
- KI-Integration über Ollama (`phi4-mini:latest`)
- Natürliche und empathische Antworten
- Steuerung von Kopf und Antennen
- Situationsabhängige Gesten

**Verfügbare Gesten:** Begrüßung, Freude, Nachdenken, Neugier, Empathie, Zustimmung, Ablehnung und Verabschiedung.

## Technologien

- Python 3.14
- Reachy Mini SDK
- MuJoCo
- Ollama und Phi-4 Mini
- Visual Studio Code

## Projektstruktur

```text
SCED_Reachy/
├── main.py                 # Programmstart
├── dialogue.py             # Gesprächssteuerung
├── llm_client.py           # KI-Verbindung
├── reachy_controller.py   # Roboterbewegungen
├── reachy_sim/             # Virtuelle Umgebung
└── README.md               # Dokumentation
```

## Installation und Start

### 1. Repository herunterladen

GitHub-Repository: [SCED_Reachy](https://github.com/JasminPfleger/SCED_Reachy)

```powershell
git clone https://github.com/JasminPfleger/SCED_Reachy.git
cd SCED_Reachy
code .
```

### 2. Python-Umgebung einrichten

```powershell
py -3.14 -m venv reachy_sim
.\reachy_sim\Scripts\Activate.ps1
pip install reachy_mini mujoco
```

### 3. Ollama einrichten

Ollama installieren und das Sprachmodell herunterladen:

```powershell
ollama pull phi4-mini:latest
```

### 4. RUDI starten

**Terminal 1 – MuJoCo-Simulator:**

```powershell
.\reachy_sim\Scripts\Activate.ps1
reachy-mini-daemon --sim
```

**Terminal 2 – RUDI:**

```powershell
.\reachy_sim\Scripts\Activate.ps1
python main.py
```

Ollama und der Simulator müssen während des Gesprächs laufen.

### 5. Beenden

In beiden Terminals `Strg + C` drücken.

## Mock-Modus

Zum Testen ohne Simulator:

```powershell
python main.py --mock
```

Dabei werden die Gesten nur im Terminal ausgegeben.

## Hinweis

RUDI wird aktuell ausschließlich lokal in der MuJoCo-Simulation betrieben. Es besteht keine Verbindung zu einem physischen Reachy Mini.

## Zukünftige Erweiterungen

- Sprachsteuerung über Mikrofon
- Sprachausgabe über Lautsprecher
- Verbesserung der Gesprächsqualität
- Erweiterung der Gesten und Interaktionen