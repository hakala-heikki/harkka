
from datetime import datetime, timezone

COMMANDS = {
    "help": {
        "name": "help",
        "description": "Shows help panel",
        "usage": "help"
    },
    "go": {
        "name": "go",
        "description": "",
        "usage": "go <direction>"
    },
    "look": {
        "name": "look",
        "description": "",
        "usage": "look <itemcode>"
    },
    "inventory": {
        "name": "inventory",
        "description": "Show inventory panel",
        "usage": "toggle inventory"
    },
    "take": {
        "name": "take",
        "description": "",
        "usage": "take <itemcode>"
    },
    "drop": {
        "name": "drop",
        "description": "",
        "usage": "drop <itemcode>"
    },
    "save": {
        "name": "save",
        "description": "Saves the game",
        "usage": "save"
    },
    "load": {
        "name": "load",
        "description": "Loads game from save",
        "usage": "load"
    },
    "use": {
        "name": "use",
        "description": "",
        "usage": "use <itemcode>"
    },
    "log": {
        "name": "log",
        "description": "Shows captains log",
        "usage": "log"
     },
    "quit": {
        "name": "quit",
        "description": "Quits the game",
        "usage": "quit"
     }

}

MIN_TERMINAL = (100, 27)


def get_stardate() -> str:
    launch_time_date = datetime(1969, 7, 16, 13, 32,
                                tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    from_launch_seconds = (now - launch_time_date).total_seconds()
    from_launch_dates = from_launch_seconds / 86400
    stardate = (from_launch_dates / 365.2425) * 1000
    return f"{stardate:.1f}"
