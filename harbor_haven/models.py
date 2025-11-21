"""Core data models for the Harbor Haven prototype."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class Badge:
    name: str
    description: str


@dataclass
class MiniGame:
    name: str
    description: str
    max_players: int

    def play(self, players: List["Player"]) -> str:
        if not players:
            return "No players joined this mini-game."
        participant_names = ", ".join(p.name for p in players)
        return (
            f"{participant_names} tackled '{self.name}'. "
            "They worked together and earned shells for their effort!"
        )


@dataclass
class Task:
    name: str
    description: str
    reward_shells: int


@dataclass
class CommunityProject:
    name: str
    description: str
    progress: int = 0
    goal: int = 100

    def contribute(self, amount: int) -> str:
        self.progress = min(self.goal, self.progress + amount)
        return (
            f"Progress toward '{self.name}': {self.progress}/{self.goal}."
        )

    @property
    def completed(self) -> bool:
        return self.progress >= self.goal


@dataclass
class Island:
    name: str
    theme: str
    tasks: List[Task] = field(default_factory=list)
    mini_games: List[MiniGame] = field(default_factory=list)


@dataclass
class HousingItem:
    name: str
    category: str
    cost_shells: int


@dataclass
class House:
    name: str
    items: List[HousingItem] = field(default_factory=list)

    def add_item(self, item: HousingItem) -> None:
        self.items.append(item)

    def describe(self) -> str:
        if not self.items:
            return "Your Harbor Home is cozy but empty. Add some décor!"
        details = ", ".join(item.name for item in self.items)
        return f"Your Harbor Home features: {details}."


@dataclass
class Player:
    name: str
    shells: int = 0
    pearls: int = 0
    badges: List[Badge] = field(default_factory=list)
    home: House = field(default_factory=lambda: House(name="Harbor Home"))
    friends: List[str] = field(default_factory=list)
    party: List[str] = field(default_factory=list)

    def award_badge(self, badge: Badge) -> None:
        if badge not in self.badges:
            self.badges.append(badge)

    def add_friend(self, friend_name: str) -> None:
        if friend_name not in self.friends:
            self.friends.append(friend_name)

    def join_party(self, member_name: str) -> None:
        if member_name not in self.party:
            self.party.append(member_name)

    def earn_shells(self, amount: int) -> None:
        self.shells += amount

    def spend_shells(self, amount: int) -> bool:
        if amount > self.shells:
            return False
        self.shells -= amount
        return True

    def purchase_item(self, item: HousingItem) -> str:
        if self.spend_shells(item.cost_shells):
            self.home.add_item(item)
            return f"Purchased {item.name} for {item.cost_shells} shells."
        return "Not enough shells to purchase this item."


@dataclass
class EventCalendar:
    upcoming_events: List[str] = field(default_factory=list)

    def schedule_event(self, description: str) -> None:
        self.upcoming_events.append(description)

    def describe(self) -> str:
        if not self.upcoming_events:
            return "No upcoming events—check back soon for new island festivals!"
        return "Upcoming events: " + "; ".join(self.upcoming_events)


@dataclass
class World:
    islands: List[Island]
    community_project: CommunityProject
    event_calendar: EventCalendar
    guardians_enabled: bool = True
    safe_chat_phrases: List[str] = field(default_factory=lambda: [
        "Hello!", "Want to play?", "Great job!", "Let's decorate.",
    ])

    def find_island(self, name: str) -> Optional[Island]:
        return next((island for island in self.islands if island.name == name), None)

