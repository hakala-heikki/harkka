######################################
#
# Models, sisältää Item, Location, Player luokat
#
######################################
from dataclasses import dataclass


@dataclass
class Location:
    """
    Location dataluokka, sisältää kartan paikkojen tiedot
    siististi luokassa

    Parametrit:
    id, name, description, exits, items, visited
    """
    id: str
    name: str
    description: str
    exits: dict
    items: list
    visited: bool = False

    @classmethod
    def from_dict(cls, location_id, data):
        """
        Ottaa dictionary id:n, datan ja palauttaa luokkaolion
        """
        return cls(
            id=location_id,
            name=data["name"],
            description=data["description"],
            exits=dict(data["exits"]),
            items=list(data["items"]),
            visited=data.get("visited", False)
        )

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "description": self.description,
            "exits": self.exits,
            "items": self.items,
            "visited": self.visited
        }


@dataclass
class Item:
    """
    Item dataluokka, sisältää esineiden tiedot siististi luokassa

    Parametrit:
    id, name, description, points
    """
    id: str
    name: str
    description: str
    points: int
    icon: str
    code: str
    aliases: list

    @classmethod
    def from_dict(cls, item_id, data):
        """
        Ottaa dictionary id:n, datan ja palauttaa luokkaolion
        """
        return cls(
            id=item_id,
            name=data["name"],
            description=data["description"],
            points=data.get("points", 0),
            icon=data.get("icon", ""),
            code=data.get("code", ""),
            aliases=data.get("aliases", [])
        )


@dataclass
class Player:
    """
    Player dataluokka, Pelaaja olio.

    Parametrit:
    name, current_location, inventory, score, completed_tasks
    """
    name: str
    current_location: str
    inventory: list[Item]
    score: int
    completed_tasks: list
    selected_item: str = ""

    def add_item(self, item):

        self.inventory.append(item)

    @classmethod
    def from_dict(cls, data):
        """
        Ottaa dictionary datan ja palauttaa luokkaolion
        """
        return cls(
            name=data["name"],
            current_location=data.get("current_location", ""),
            inventory=list(data.get("inventory", [])),
            score=data.get("score", 0),
            completed_tasks=list(data.get("completed_tasks", [])),
        )
    def to_dict(self):

        inv = [item_id.id for item_id in self.inventory]
        return {
            "name": self.name,
            "current_location": self.current_location,
            "inventory": inv,
            "completed_tasks": self.completed_tasks,
            "selected_item": self.selected_item,
            "score": self.score
        }

