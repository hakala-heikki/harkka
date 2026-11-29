
from datetime import datetime, timezone

COMMANDS = {
    "help": {
        "name": "help",
        "description": "Print help screen",
        "usage": "help <command>"
    },
    "go": {
        "name": "go",
        "description": "Usage go <direction>",
        "usage": "go <direction>"
    },
    "look": {
        "name": "look",
        "description": "Usage look <itemcode> as an example: look trc",
        "usage": "look <itemcode>"
    },
    "inventory": {
        "name": "inventory",
        "description": "Show inventory screen",
        "usage": "toggle inventory"
    },
    "take": {
        "name": "take",
        "description": "Usage take <itemcode> as an example: take trc",
        "usage": "take <itemcode>"
    },
    "drop": {
        "name": "drop",
        "description": "Usage drop <itemcode> as an example: drop trc",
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
        "description": "Usage use <itemcode> as an example: use trc",
        "usage": "use <itemcode>"
    },"log": {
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

MIN_TERMINAL = (100, 25)


def get_stardate() -> str:
    launch_time_date = datetime(1969, 7, 16, 13, 32,
                                tzinfo=timezone.utc)
    now = datetime.now(timezone.utc)
    from_launch_seconds = (now - launch_time_date).total_seconds()
    from_launch_dates = from_launch_seconds / 86400
    stardate = (from_launch_dates / 365.2425) * 1000
    return f"{stardate:.1f}"
