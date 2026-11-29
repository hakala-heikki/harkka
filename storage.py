######################################
#
# Funktiot mitkä hoitavat latausta / tallennusta
#
######################################
import json
from pathlib import Path

from models import Location, Item, Player


def load_data_from_file(filepath: str | Path) -> tuple[bool, dict]:
    """
    Lukee annetun tiedoston ja palauttaa tuplen (success, data)

    Parametrit
    filepath
    """

    try:
        with open(filepath, "r", encoding="utf-8") as fileh:
            raw_json: dict = json.load(fileh)
    except FileNotFoundError:
        err_msg = f"{filepath} not found."
        return (False, {"error": err_msg})
    except json.JSONDecodeError:
        err_msg = f"Json decode error in file: {filepath}"
        return (False, {"error": err_msg})
    return (True, raw_json)


def load_items(filepath: str | Path) -> tuple[bool,
                                              dict]:
    """
    Lataa esineet json tiedostosta

    Parametrit
    filepath
    """
    items: dict[str, Item] = {}
    success, raw_json = load_data_from_file(filepath)

    if not success:
        return (success, raw_json)

    try:
        for item_id, data in raw_json.items():
            items[item_id] = Item.from_dict(item_id, data)

    except KeyError:
        return (False, {"err": "Key error", "module": "Item"})
    except AttributeError:
        return (False, {"err": "Attribute error", "module": "Item"})
    except TypeError:
        return (False, {"err": "Type error", "module": "Item"})

    return (success, items)


def load_locations(filepath: str | Path) -> tuple[bool, dict]:
    """
    Lataa lokaatiot json tiedostosta

    Parametrit
    filepath
    """
    locations: dict[str, Location] = {}
    success, raw_json = load_data_from_file(filepath)

    if not success:
        return (success, raw_json)

    try:
        for location_id, data in raw_json.items():
            locations[location_id] = Location.from_dict(location_id,
                                                        data)
    except KeyError:
        return (False, {"err": "Key error",
                        "module": "Location"})
    except AttributeError:
        return (False, {"err": "Attribute error",
                        "module": "Location"})
    except TypeError:
        return (False, {"err": "Type error",
                        "module": "Location"})

    return (success, locations)


def resolve_data_path(filepath: str):
    """
    Resolvaa annetun filepath parametrin todellisen data kansion polun

    Parametrit
    filepath
    """
    base_dir = Path(filepath).resolve().parent
    return base_dir / "data"


def load_world(calling_path) -> tuple[bool, dict, dict]:
    """
    Lataa maailman datan ja palauttaa tuplen missä (bool, dict, dict)

    Parametrit
    calling_path
    """

    data_dir = resolve_data_path(calling_path)

    loc_success, loc_data = load_locations(data_dir / "map.json")
    item_success, item_data = load_items(data_dir / "items.json")

    if loc_success and item_success:
        return (True, loc_data, item_data)
    else:
        return (False, loc_data, item_data)

def save_game(player: Player, locations):

    save_path = resolve_data_path(__file__)
    save_file = save_path / "save.json"
    loc_data = {location.id:location.to_dict() for location in
                locations.values()}
    save_data = {
        "player": player.to_dict(),
        "locations": loc_data
    }
    with open(save_file, "w", encoding="UTF-8") as fh:
        json.dump(save_data, fh)

