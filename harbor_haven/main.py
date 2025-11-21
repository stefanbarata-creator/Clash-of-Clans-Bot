"""Run a small scripted session of the Harbor Haven prototype."""
from __future__ import annotations

import argparse

from .gameplay import build_default_world, showcase_features
from .models import Player


def run_demo_session(player_name: str = "Ari") -> str:
    player = Player(name=player_name)
    world = build_default_world()
    logs = showcase_features(player, world)
    return "\n".join(logs)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run a Harbor Haven demo session.")
    parser.add_argument("--player-name", default="Ari", help="Name to use for the demo player")
    args = parser.parse_args()

    print(run_demo_session(args.player_name))

