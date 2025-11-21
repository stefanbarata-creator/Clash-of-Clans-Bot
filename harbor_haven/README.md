# Harbor Haven Prototype

This folder contains a small, text-based prototype of **Harbor Haven**, an original social game concept that focuses on collaboration, cozy exploration, and safety-first play.

## What the prototype does
- Sets up a world with multiple themed islands, daily tasks, and mini-games.
- Simulates social features like parties, friends, badges, and housing decoration.
- Tracks a shared community project and event calendar.
- Prints a short session transcript showing how a play session might flow.

## Running the demo
Make sure you're in the repository root, then run:

```bash
python -m harbor_haven.main
```

You can override the player name:

```bash
python -m harbor_haven.main --player-name Mira
```

Alternatively, import and reuse the helper in your own scripts:

```python
from harbor_haven.main import run_demo_session
print(run_demo_session("Mira"))
```

## File overview
- `models.py` – core data structures for islands, tasks, mini-games, housing, badges, players, and world state.
- `gameplay.py` – helper routines to build a default world and simulate activities.
- `main.py` – entry point that runs a scripted session for demonstration.

