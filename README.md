# Safety in RL

Hier vergleichen wir PPO, PPO-Lagrangian und PPO-Sauté mit [OmniSafe](https://github.com/PKU-Alignment/omnisafe). Ein Agent lernt in einer Simulation, ein Ziel zu erreichen. Neben seiner Belohnung betrachten wir die Kosten für Sicherheitsverletzungen.

Du kannst das Projekt mit **VS Code oder PyCharm** bearbeiten. Diese Anleitung führt zuerst durch die gemeinsame Installation und zeigt danach, wie du den Editor einrichtest.

## Bevor du anfängst

Die folgenden Schritte sind für **Ubuntu 22.04** und für **Windows mit WSL 2 und Ubuntu 22.04** gedacht. Wir verwenden Python 3.10 und die Paketversionen aus `requirements-safety.txt`. OmniSafe unterstützt Windows nicht offiziell; deshalb verwenden wir unter Windows Ubuntu über WSL.

Du brauchst eine Internetverbindung für die Installation. Das Training läuft auf der CPU; eine NVIDIA-Grafikkarte ist dafür nicht erforderlich. Für das Simulationsfenster brauchst du unter Windows ein aktuelles WSL mit [Unterstützung für grafische Anwendungen (WSLg)](https://learn.microsoft.com/windows/wsl/tutorials/gui-apps).

**Wichtig ist, in welchem Terminal du arbeitest:**

| Terminal | Dafür verwenden wir es |
| --- | --- |
| Windows PowerShell | Ubuntu installieren und starten |
| Ubuntu-Terminal | Python-Pakete installieren und den Code ausführen |

Wenn du bereits Ubuntu 22.04 direkt auf deinem Rechner nutzt, beginne bei [Projekt in Ubuntu einrichten](#2-projekt-in-ubuntu-einrichten).

## 1. Unter Windows: Ubuntu einrichten

Öffne PowerShell und prüfe, welche Linux-Distributionen vorhanden sind:

```powershell
wsl --list --verbose
```

Steht dort bereits `Ubuntu-22.04` mit `VERSION 2`, kannst du es direkt starten:

```powershell
wsl -d Ubuntu-22.04
```

Falls bei Ubuntu noch `VERSION 1` steht, wandle es vorher in PowerShell in WSL 2 um:

```powershell
wsl --set-version Ubuntu-22.04 2
```

Wenn dort nur `docker-desktop` steht oder noch keine Distribution vorhanden ist, installiere Ubuntu. Öffne dafür PowerShell **als Administrator**:

```powershell
wsl --install -d Ubuntu-22.04
```

Starte Windows neu, falls du dazu aufgefordert wirst, und öffne danach **Ubuntu 22.04** über das Startmenü. Beim ersten Start legst du einen Linux-Benutzernamen und ein Passwort an. Während du das Passwort eintippst, erscheinen keine Zeichen. Das ist normal.

`Stopped` in der WSL-Liste ist ebenfalls normal: Die Distribution ist installiert und wird beim Öffnen gestartet. Der Stern `*` markiert die Standard-Distribution. Um Ubuntu bei einem einfachen Aufruf von `wsl` zu starten, kannst du in PowerShell optional Folgendes setzen:

```powershell
wsl --set-default Ubuntu-22.04
```

Ab jetzt führst du die Installationsbefehle **im Ubuntu-Terminal** aus. Du erkennst es typischerweise an einer Eingabezeile wie `name@rechner:~$`.

## 2. Projekt in Ubuntu einrichten

### Systempakete installieren

Führe diese Befehle im Ubuntu-Terminal aus:

```bash
sudo apt update
sudo apt install -y git python3.10 python3.10-venv libgl1 libglfw3 libosmesa6 rsync
```

`sudo` fragt nach dem Linux-Passwort, das du bei der Einrichtung vergeben hast. Auch hier wird beim Tippen nichts angezeigt.

### Projekt herunterladen

Für die Anleitung legen wir das Projekt in deinem Ubuntu-Benutzerordner ab:

```bash
cd ~
git clone https://github.com/MoAli54321/safe-rl.git
cd safe-rl
```

Wenn du das Repository dort schon heruntergeladen hast, reicht `cd ~/safe-rl`. Falls du eine Kopie unter Windows hast, kannst du sie behalten. Für diese Anleitung verwendest du die Kopie in Ubuntu. Achte später im Editor darauf, genau diesen Ordner zu öffnen.

### Eigene Python-Umgebung erstellen

Eine virtuelle Umgebung, kurz **venv**, ist ein Ordner mit den Python-Paketen für dieses Projekt. Jeder erstellt diese Umgebung auf seinem eigenen Rechner. Sie wird nicht auf GitHub mitgeliefert.

Im Projektordner einmal ausführen:

```bash
python3.10 -m venv .venv
```

Danach aktivieren:

```bash
source .venv/bin/activate
```

Am Anfang der Eingabezeile steht jetzt meist `(.venv)`. Prüfe, welches Python verwendet wird:

```bash
python --version
python -c "import sys; print(sys.executable)"
```

Die Version sollte `Python 3.10.x` sein. Der ausgegebene Pfad sollte auf `/safe-rl/.venv/bin/python` enden. Diesen vollständigen Pfad brauchst du später eventuell für deinen Editor.

Der Ordnername `.venv` sagt nichts über die Python-Version aus. Auch `.venv310` ist nur ein möglicher Name. Die Version wird durch das Python festgelegt, mit dem du die Umgebung erstellst. Eine unter Windows erstellte Umgebung mit `Scripts/python.exe` kannst du in Ubuntu nicht als Linux-Umgebung verwenden; erstelle dafür die Umgebung in der Ubuntu-Kopie des Projekts.

### Python-Pakete installieren

Mit aktivierter `.venv` im Projektordner:

```bash
python -m pip install --upgrade pip "setuptools<81" wheel
```

Für den Start reicht die CPU-Ausgabe von PyTorch. Installiere sie mit dem offiziellen PyTorch-Paketindex:

```bash
python -m pip install torch==2.5.1 --index-url https://download.pytorch.org/whl/cpu
```

Danach die übrigen Abhängigkeiten installieren:

```bash
python -m pip install -r requirements-safety.txt
```

Die Datei legt unter anderem `omnisafe==0.5.0`, `safety-gymnasium==1.0.0`, `numpy==1.23.5` und `moviepy==1.0.3` fest. Weitere benötigte Python-Pakete, einschließlich MuJoCo, werden als Abhängigkeiten installiert. Der Download kann einige Zeit dauern. Warte, bis wieder die Eingabezeile erscheint; falls eine Fehlermeldung kommt, kläre diese vor dem nächsten Schritt.

## 3. Installation ausprobieren

Prüfe zunächst im Ubuntu-Terminal, ob sich die Bibliotheken laden lassen:

```bash
python -c "import torch, safety_gymnasium, omnisafe; print('Importe erfolgreich')"
```

Wenn `Importe erfolgreich` erscheint, starte die kurze Simulation:

```bash
python test_environment.py
```

Es sollte ein Fenster mit einem Roboter erscheinen. `test_environment.py` bewegt ihn mit zufälligen Aktionen in `SafetyPointGoal1-v0` und zeigt Belohnung und Kosten im Terminal an. Es findet dabei kein Training statt. Du kannst den Lauf mit `Strg+C` im Terminal beenden.

## 4. In VS Code arbeiten

Unter Windows installierst du VS Code und die Microsoft-Erweiterung **WSL**. Öffne anschließend im Ubuntu-Terminal den Projektordner:

```bash
cd ~/safe-rl
code .
```

Beim ersten Start richtet VS Code seine Verbindung zu WSL ein. Unten links sollte anschließend eine WSL-Verbindung zu **Ubuntu-22.04** angezeigt werden. Installiere in diesem Fenster auch die Erweiterung **Python** von Microsoft; falls angeboten, wähle **Install in WSL**.

Wenn `code .` nicht gefunden wird, kannst du in VS Code mit `Strg+Umschalt+P` den Befehl **WSL: Connect to WSL using Distro** auswählen, `Ubuntu-22.04` öffnen und über **File → Open Folder** den Ubuntu-Projektordner auswählen. Details: [VS Code mit WSL](https://code.visualstudio.com/docs/remote/wsl).

Wenn du Ubuntu direkt als Betriebssystem verwendest, öffne `~/safe-rl` lokal in VS Code und installiere die Microsoft-Erweiterung **Python**. Die WSL-Schritte entfallen dann.

Für die Python-Auswahl:

1. Öffne `main.py`.
2. Drücke `Strg+Umschalt+P` und suche **Python: Select Interpreter**.
3. Wähle die erstellte `.venv` mit Python 3.10.
4. Falls sie fehlt, wähle **Enter interpreter path** und trage den vollständigen Pfad ein, den `python -c "import sys; print(sys.executable)"` in der aktivierten Umgebung ausgibt.

„Select Environment“ bezieht sich hier auf deine Python-Installation. Die Umgebung muss vorher wie oben beschrieben erstellt worden sein. Weitere Hinweise stehen in der [Python-Dokumentation von VS Code](https://code.visualstudio.com/docs/python/environments).

Danach kannst du über **Run Python File in Terminal** starten. Achte darauf, dass du im Terminal Eingaben machen kannst, denn das Programm fragt nach dem Algorithmus.

## 5. In PyCharm arbeiten

Öffne genau den Projektordner, den du in Ubuntu eingerichtet hast. Unter Windows findest du ihn über **File → Open** beispielsweise unter:

```text
\\wsl.localhost\Ubuntu-22.04\home\DEIN-LINUX-BENUTZERNAME\safe-rl
```

Ersetze `DEIN-LINUX-BENUTZERNAME` durch deinen bei Ubuntu angelegten Benutzernamen. Den Ubuntu-Projektpfad kannst du auch mit `pwd` im Projektordner nachsehen.

**Mit WSL-Interpreter-Unterstützung in PyCharm Pro:** Öffne die Einstellungen für **Python Interpreter**, wähle **Add Interpreter → On WSL**, dann `Ubuntu-22.04` und eine **bestehende** virtuelle Umgebung. Verwende den vollständigen Pfad zu `.venv/bin/python`, den du oben ermittelt hast. Die Menübezeichnungen können je nach Version etwas abweichen. Anschließend lässt sich `main.py` über das grüne Dreieck starten. Siehe [PyCharm: WSL-Interpreter einrichten](https://www.jetbrains.com/help/pycharm/using-wsl-as-a-remote-interpreter.html).

**Wenn „On WSL“ in deiner Edition fehlt:** Du kannst die Dateien weiterhin in PyCharm bearbeiten und das Programm im Ubuntu-Terminal starten. Für das integrierte Terminal kannst du unter **Settings → Tools → Terminal → Shell path** Folgendes eintragen und danach ein neues Terminal öffnen:

```text
wsl.exe -d Ubuntu-22.04
```

Dort führst du die Befehle aus dem nächsten Abschnitt aus. Ein externes Ubuntu-Terminal funktioniert genauso.

Wenn du Ubuntu direkt als Betriebssystem verwendest, öffne `~/safe-rl` in PyCharm und wähle `.venv/bin/python` als bestehenden lokalen Python-Interpreter aus.

## 6. Training starten und später weiterarbeiten

Bei jedem neuen Ubuntu-Terminal öffnest du den Projektordner und aktivierst die bereits erstellte Umgebung:

```bash
cd ~/safe-rl
source .venv/bin/activate
python main.py
```

Das Programm fragt:

```text
1 = PPOLag, 2 = Sauté, 3 = PPO:
```

Gib `1`, `2` oder `3` ein und drücke Enter. Danach startet das Training. Eine Wartezeit an dieser Stelle kann also einfach bedeuten, dass das Programm noch auf deine Eingabe wartet.

Während des Trainings erscheinen Fortschritt und Messwerte im Terminal. Nach jedem Seed öffnet sich die Simulation zur Auswertung; danach folgt der nächste Seed. Das vollständige Training kann auf der CPU längere Zeit dauern.

Aktuell verwendet `main.py` folgende Einstellungen:

| Einstellung | Wert |
| --- | --- |
| Umgebung | `SafetyCarGoal1-v0` |
| Seeds | `0`, `1`, `2`, nacheinander |
| Trainingsschritte | `100.000` pro Seed |
| Schritte pro Epoche | `20.000`, also 5 Epochen pro Seed |
| Auswertung | 10 Episoden nach jedem Training |

Am Ende werden Reward, Kosten und Verletzungsrate für jeden Seed im Terminal ausgegeben. Die Trainingsdaten und Modelle landen in getrennten Unterordnern von `runs/`. Dieser Ordner, `.venv` und gespeicherte `*.pt`-Modelle sind in `.gitignore` eingetragen und werden nicht automatisch auf GitHub hochgeladen.

## Wenn etwas nicht klappt

| Meldung oder Problem | Nächster Schritt |
| --- | --- |
| `WSL_E_DISTRO_NOT_FOUND` | In PowerShell `wsl --list --verbose` prüfen. Für diese Anleitung muss `Ubuntu-22.04` installiert sein. Mit `wsl -d Ubuntu-22.04` öffnen. |
| In der WSL-Liste steht nur `docker-desktop` | Ubuntu zusätzlich wie in Schritt 1 installieren. |
| `python3.10: command not found` oder fehlendes `venv` | Die Systempakete aus Schritt 2 in Ubuntu 22.04 installieren. |
| `.venv/bin/activate: No such file or directory` | Mit `pwd` prüfen, ob du im richtigen Ubuntu-Projektordner bist. Falls die Linux-Umgebung fehlt, Schritt 2 ab „Eigene Python-Umgebung erstellen“ ausführen. |
| `No module named omnisafe` oder `safety_gymnasium` | `.venv` aktivieren und `python -m pip install -r requirements-safety.txt` ausführen. Im Editor denselben Interpreter auswählen. |
| VS Code zeigt keine `.venv` an | WSL-Verbindung zu Ubuntu prüfen, Python-Erweiterung in WSL installieren und den vollständigen Interpreter-Pfad wie in Schritt 4 auswählen. |
| Der Code läuft im Terminal, aber nicht mit dem Dreieck | Der Editor verwendet möglicherweise einen anderen Interpreter. Mit `python -c "import sys; print(sys.executable)"` vergleichen. |
| Kein Fenster, GLFW-/OpenGL-Fehler | Prüfe die Grafikpakete aus Schritt 2 und die [WSLg-Voraussetzungen](https://learn.microsoft.com/windows/wsl/tutorials/gui-apps). Bei Bedarf WSL in PowerShell mit `wsl --update` aktualisieren. |

Wenn ein Fehler bleibt, teile die vollständige Ausgabe ab `Traceback` mit. Nenne außerdem Betriebssystem, Editor und die Ausgabe von `python --version` sowie `python -c "import sys; print(sys.executable)"`. Damit lässt sich erkennen, in welcher Umgebung der Fehler auftritt.

## Weiterführende Dokumentation

- [OmniSafe: Installation und unterstützte Systeme](https://github.com/PKU-Alignment/omnisafe#installation)
- [Python: Virtuelle Umgebungen](https://docs.python.org/3.10/library/venv.html)
- [PyTorch: Installation der Version 2.5.1](https://pytorch.org/get-started/previous-versions/#v251)
- [Microsoft: WSL-Befehle](https://learn.microsoft.com/windows/wsl/basic-commands)
