# Safety in RL

Erste Versuche mit SafetyPointGoal1-v0.

## Umgebung anschauen

`test_environment.py` zeigt den Roboter mit zufälligen Aktionen.

Im PyCharm-Terminal (PowerShell), im Projektordner:

```powershell
wsl -d Ubuntu -- /root/.venvs/safety-rl/bin/python test_environment.py
```

## Lernverfahren ausprobieren

`main.py` startet einen kurzen Trainingslauf mit Terminalausgaben.

```powershell
wsl -d Ubuntu -- /root/.venvs/safety-rl/bin/python main.py
```

Das Verfahren wird in `main.py` eingestellt:

- `'PPOLag'`: PPO-Lagrangian
- `'PPOSaute'`: Sauté mit PPO

2000 Schritte dienen zum Ausprobieren.
Ergebnisse werden automatisch unter `runs` gespeichert.
Mit **Strg+C** lässt sich ein Lauf abbrechen.

## Bibliotheken

`requirements-safety.txt` enthält die benötigten Paketversionen.
