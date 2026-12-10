# Safety in RL

Dieses Projekt trainiert PPO, PPO-Lagrangian und PPO-Sauté mit OmniSafe in der Umgebung `SafetyCarGoal1-v0`.

## Voraussetzungen

- Ubuntu 22.04 oder Windows mit WSL 2 und Ubuntu 22.04. OmniSafe unterstützt Windows nicht offiziell; siehe die [OmniSafe-Installationshinweise](https://github.com/PKU-Alignment/omnisafe#installation).
- Python 3.10, Git und eine Internetverbindung für die Installation.
- Für das Simulationsfenster unter Windows wird eine funktionierende grafische Umgebung in WSL benötigt, zum Beispiel [WSLg](https://learn.microsoft.com/windows/wsl/tutorials/gui-apps).

### Windows: WSL und Ubuntu installieren

Falls WSL und Ubuntu 22.04 noch nicht installiert sind, PowerShell **als Administrator** öffnen und ausführen:

```powershell
wsl --install -d Ubuntu-22.04
```

Windows bei Aufforderung neu starten. Anschließend Ubuntu 22.04 öffnen und den Anweisungen zur Einrichtung eines Linux-Benutzerkontos folgen. Details stehen in der [WSL-Anleitung von Microsoft](https://learn.microsoft.com/windows/wsl/install).

Die folgenden Befehle werden im **Ubuntu-Terminal** ausgeführt, nicht in PowerShell oder Git Bash. Auf einem Rechner mit Ubuntu 22.04 können sie direkt im Terminal verwendet werden.

## Projekt einrichten

1. Systempakete installieren:

   ```bash
   sudo apt update
   sudo apt install -y git python3.10 python3.10-venv libgl1 libglfw3 libosmesa6
   ```

2. Repository mit dem Branch `meine-loesung` herunterladen und öffnen:

   ```bash
   git clone --branch meine-loesung https://github.com/MoAli54321/safe-rl.git
   cd safe-rl
   ```

   Falls das Repository bereits heruntergeladen wurde, öffne stattdessen den vorhandenen Projektordner und wechsle zum Branch `meine-loesung`.

3. Eine virtuelle Python-Umgebung im Projektordner erstellen und aktivieren:

   ```bash
   python3.10 -m venv .venv
   source .venv/bin/activate
   ```

4. Die Python-Pakete aus `requirements-safety.txt` installieren:

   ```bash
   python -m pip install --upgrade pip
   python -m pip install -r requirements-safety.txt
   ```

   Die Datei enthält die Versionen von OmniSafe, Safety-Gymnasium, PyTorch und den weiteren direkten Abhängigkeiten. MuJoCo wird als Abhängigkeit von Safety-Gymnasium installiert.

5. Prüfen, ob die wichtigsten Pakete importiert werden können:

   ```bash
   python -c "import torch, safety_gymnasium, omnisafe; print('Importe erfolgreich')"
   ```

## Training starten

Im Ubuntu-Terminal im Projektordner die virtuelle Umgebung aktivieren und das Programm starten:

```bash
source .venv/bin/activate
python main.py
```

Beim Start das Verfahren auswählen: `1` für PPOLag, `2` für PPO-Sauté oder `3` für PPO. Das Skript trainiert das gewählte Verfahren nacheinander mit den Seeds `0`, `1` und `2`. Aktuell sind pro Seed `100.000` Trainingsschritte und `20.000` Schritte pro Epoche eingestellt. Anschließend wird jedes Modell mit zehn Episoden ausgewertet. Das Training kann mit `Strg+C` abgebrochen werden.

Die Trainingsdaten und Modelle liegen unter `runs/`. Dieser Ordner und `*.pt`-Modelle sind in `.gitignore` eingetragen und werden nicht automatisch auf GitHub hochgeladen.

## Umgebung anschauen

Mit dem folgenden Befehl startet ein kurzer Lauf mit zufälligen Aktionen in `SafetyPointGoal1-v0`:

```bash
python test_environment.py
```

## Bei Fehlern

- Prüfe mit `python --version`, ob in der aktivierten Umgebung Python 3.10 verwendet wird. Wenn ein Paket nicht gefunden wird, aktiviere `.venv` und installiere `requirements-safety.txt` im Ubuntu-Terminal.
- Wenn sich kein Fenster öffnet, prüfe die [Voraussetzungen für grafische Linux-Anwendungen unter WSL](https://learn.microsoft.com/windows/wsl/tutorials/gui-apps). Das Fenster wird für `test_environment.py` und die Auswertung in `main.py` verwendet.
- Falls ein Fehler bleibt, teile die vollständige Fehlermeldung ab `Traceback` sowie Betriebssystem und Python-Version mit.
