"""Gameplay helpers for the Harbor Haven prototype."""
from __future__ import annotations

import random
from typing import List

from .models import (
    Badge,
    CommunityProject,
    EventCalendar,
    HousingItem,
    Island,
    MiniGame,
    Player,
    Task,
    World,
)


def build_default_world() -> World:
    # Define mini-games
    harbor_hop = MiniGame(
        name="Harbor Hop",
        description="Hop across floating crates in a light platforming challenge.",
        max_players=6,
    )
    coral_chorus = MiniGame(
        name="Coral Chorus",
        description="A rhythm pad game where timing as a group matters.",
        max_players=8,
    )
    gleam_grotto = MiniGame(
        name="Gleam Grotto",
        description="Match-3 with co-op assists that chain bonuses.",
        max_players=4,
    )

    # Define tasks
    coral_commons_tasks = [
        Task("Collect Driftwood", "Gather driftwood for the campfire.", 15),
        Task("Plant Sea-Flowers", "Brighten the commons with fresh blooms.", 20),
    ]
    whispering_woods_tasks = [
        Task("Clear Paths", "Remove fallen branches to open new trails.", 25),
        Task("Guide Fireflies", "Escort lost fireflies back to the grove.", 30),
    ]

    # Define islands
    islands = [
        Island(
            name="Coral Commons",
            theme="Starter social hub",
            tasks=coral_commons_tasks,
            mini_games=[harbor_hop, coral_chorus],
        ),
        Island(
            name="Whispering Woods",
            theme="Co-op quests under glowing canopies",
            tasks=whispering_woods_tasks,
            mini_games=[harbor_hop, gleam_grotto],
        ),
        Island(
            name="Lighthouse Labs",
            theme="Puzzle experiments and tinkering challenges",
            tasks=[Task("Calibrate Beacons", "Align beams to guide ships.", 35)],
            mini_games=[coral_chorus],
        ),
    ]

    # Community project and events
    project = CommunityProject(
        name="Restore the Lighthouse",
        description="Gather materials and teamwork to power up the lighthouse again.",
        goal=200,
    )
    calendar = EventCalendar(
        upcoming_events=[
            "Harbor Parade this Saturday!",
            "Sea-Glass Crafting Expo next week",
        ]
    )

    return World(islands=islands, community_project=project, event_calendar=calendar)


def simulate_daily_tasks(player: Player, island: Island) -> List[str]:
    logs = [f"Heading to {island.name} — {island.theme}."]
    for task in island.tasks:
        player.earn_shells(task.reward_shells)
        logs.append(
            f"Completed '{task.name}' and earned {task.reward_shells} shells: {task.description}"
        )
    return logs


def simulate_mini_games(player: Player, island: Island) -> List[str]:
    logs: List[str] = []
    for game in island.mini_games:
        party = [player]
        # Simulate party members joining if capacity allows
        potential_party = ["River", "Sol", "Kai", "Marin", "Echo", "Reef"]
        random.shuffle(potential_party)
        for name in potential_party:
            if len(party) >= game.max_players:
                break
            party.append(Player(name=name))
        logs.append(game.play(party))
        player.earn_shells(10)
        logs.append("You earned 10 shells for participating!")
    return logs


def decorate_home(player: Player) -> List[str]:
    catalog = [
        HousingItem("Shell Windchime", "Decor", 15),
        HousingItem("Seagrass Rug", "Decor", 25),
        HousingItem("Tidepool Planter", "Plant", 20),
    ]
    logs = ["Visiting Harbor Home to decorate."]
    for item in catalog:
        logs.append(player.purchase_item(item))
    logs.append(player.home.describe())
    return logs


def award_social_badges(player: Player) -> List[str]:
    badges = [
        Badge("Friendly Harbor", "Made three new friends today."),
        Badge("Party Host", "Gathered a party to explore together."),
    ]
    logs = []
    new_friends = ["River", "Sol", "Kai"]
    for friend in new_friends:
        player.add_friend(friend)
    for member in ["Echo", "Reef"]:
        player.join_party(member)
    for badge in badges:
        player.award_badge(badge)
        logs.append(f"Earned badge: {badge.name} — {badge.description}")
    return logs


def contribute_to_project(world: World) -> str:
    contribution = random.randint(20, 50)
    status = world.community_project.contribute(contribution)
    if world.community_project.completed:
        return status + " Community celebration unlocked!"
    return status


def showcase_features(player: Player, world: World) -> List[str]:
    logs: List[str] = []
    logs.append("--- Harbor Haven Prototype Session ---")
    logs.append(f"Guardian controls enabled: {world.guardians_enabled}")
    logs.append("Safe chat phrases: " + ", ".join(world.safe_chat_phrases))
    logs.append(world.event_calendar.describe())

    # Visit each island for tasks and mini-games
    for island in world.islands:
        logs.extend(simulate_daily_tasks(player, island))
        logs.extend(simulate_mini_games(player, island))

    # Housing and social systems
    logs.extend(decorate_home(player))
    logs.extend(award_social_badges(player))

    # Community project contribution
    logs.append(contribute_to_project(world))

    logs.append(f"Session complete. {player.name} now has {player.shells} shells.")
    logs.append(player.home.describe())
    logs.append("Badges: " + ", ".join(badge.name for badge in player.badges))
    logs.append("Friends list: " + ", ".join(player.friends))
    logs.append("Party members: " + ", ".join(player.party))
    return logs

