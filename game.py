######################################
#
# Gamemanager
#
######################################

from models import Player, Item, Location
from ui_v2 import GameRenderer
from utils import COMMANDS, MIN_TERMINAL
from storage import save_game, resolve_data_path
import json

class GameManager:
    def __init__(self, items: dict, locations: dict,
                 player: Player) -> None:
        self.player: Player = player
        self.items: dict[str, Item] = items
        self.locations: dict[str, Location] = locations
        self.is_running = False
        self.ui_manager = GameRenderer(COMMANDS, self.items)
        self.command_error = ""
        self.inventory_open = False
        self.help_panel = False
        self.logs = []

    def get_player_location_data(self) -> tuple[bool, Location | None]:
        if self.player.current_location not in self.locations:
            self.player.current_location = "observation_lounge"
        loc_data = self.locations.get(self.player.current_location)
        if loc_data is None:
            self.is_running = False
            return (False, None)
        return (True, loc_data)

    def call_ui_render(self) -> bool:

        terminal_current_size = self.ui_manager.get_console_size()
        prompt = "What is the meaning of life (hint: type help)"
        err_screen_active = False
        if self.command_error:
            err_msg = "Invalid command sequence: "
            err_msg += f"{self.command_error}"
            err_msg = self.ui_manager.create_styled_str(err_msg, "red")
            self.ui_manager.err_msg = err_msg
            self.command_error = ""
        choises = None
        is_terminal_small = False
        if terminal_current_size.width < MIN_TERMINAL[0]:
            is_terminal_small = True
        if terminal_current_size.height < MIN_TERMINAL[1]:
            is_terminal_small = True

        success, loc = self.get_player_location_data()
        if not success or loc is None:
            return False

        if not is_terminal_small:
            self.ui_manager.render_ui("main", self.player, loc,
                                      inv_panel=self.inventory_open,
                                      help_panel=self.help_panel,
                                      logs=self.logs)
        else:
            err_sub = f"Min/req width: {terminal_current_size.width}/"
            err_sub += f"{MIN_TERMINAL[0]}"
            err_sub += " - Min/req heigth: "
            err_sub += f"{terminal_current_size.height}"
            err_sub += f"/{MIN_TERMINAL[1]}"

            self.ui_manager.render_ui("terminal_size_err", None, None,
                                      error_subtitle=err_sub)
            prompt = "Press enter to continue"
            err_screen_active = True

        try:
            com = self.ui_manager.command_prompt(prompt, choises)
            if err_screen_active:
                return True
            self.command_error = self.cmd_handler(com)
        except KeyboardInterrupt:
            self.ui_manager.clear_console()
            msg = "Force quit detected (CTRL+C), do you want to quit?"
            try:
                com = self.ui_manager.command_prompt(msg, ["y", "n"])
            except KeyboardInterrupt:
                raise SystemExit
            if com == "y":
                self.is_running = False
                return True
            else:
                return True
        return True

    def take_item(self, target, loc: Location):

        for item_raw in loc.items:
            item = self.items.get(item_raw, None)
            if item is not None:
                if target in item.aliases:
                    loc.items.pop(loc.items.index(item.id))
                    self.locations[loc.id] = loc
                    self.player.inventory.append(item)
                    break
                continue

    def drop_item(self, target, loc: Location):

        player_inv = self.player.inventory

        for item in player_inv:
            if target in item.aliases:
                self.player.inventory.pop(player_inv.index(item))
                loc.items.append(item.id)
                break

    def can_go(self, loc: Location, target) -> bool:
        if loc.exits.get(target, None) is None:
            return False

        else:
            self.player.current_location = loc.exits[target]
            return True

    def use_item(self, target):

        used_item = None
        for item in self.player.inventory:
            if target in item.aliases:
                used_item = item
                break

        if used_item is not None:
            self.player.inventory.remove(used_item)
            self.player.score += used_item.points

    def cmd_handler(self, command: str) -> str:
        loc = self.get_player_location_data()[1]
        if loc is None:
            return "Current location is invalid"
        cmd_args = command.strip().lower().split()
        target = ""
        if len(cmd_args) == 0:
            return "Empty command!"
        if len(cmd_args) == 2:
            target = cmd_args[1]

        self.logs.insert(0, f"Command: {command}")
        if len(self.logs) > 10:
            self.logs.pop()
        match cmd_args[0]:
            case "inventory" | "i":
                self.inventory_open = (True if self.inventory_open
                                       is False else False)
            case "help" | "h":
                self.help_panel = (True if self.help_panel is False
                                   else False)
            case "go" | "g" if target:
                if not self.can_go(loc, target):
                    return f"Invalind target: {target}"
            case "quit" | "exit" | "q":
                raise SystemExit
            case "take" | "t" if target:
                self.take_item(target, loc)
            case "look" | "l" if target:
                self.player.selected_item = target
            case "drop" | "d" if target:
                self.drop_item(target, loc)
            case "log":
                self.inventory_open = False
            case "use" | "u" if target:
                self.use_item(target)
            case "save":
                save_game(self.player, self.locations)
            case "load":
                self.load_game()
            case _:
                return (f"No command found or wrong number arguments: "
                        f"{cmd_args[0]}")

        return ""

    def load_game(self):

        self.player = Player("Data", "bridge", [], [], "")
        save_path = resolve_data_path(__file__)
        save_file = save_path / "save.json"

        try:
            with open(save_file, "r") as fh:
                save_data = json.load(fh)
        except FileNotFoundError:
            return
        except json.JSONDecodeError:
            return

        player_data = save_data.get("player", {})
        inv = player_data.get("inventory", [])

        for item_id in inv:
            item =self.items.get(item_id, None)
            if item is None:
                continue
            self.player.add_item(item)

        tasks = player_data.get("completed_tasks", [])
        self.player.score = player_data.get("score", 0)
        self.player.selected_item = player_data.get("selected_item", "")
        self.player.completed_tasks = tasks

        loc_data = {}

        loc_from_file =  save_data.get("locations", [])
        for key, loc in loc_from_file.items():
            loc_data[key] = Location.from_dict(key, loc)

        self.locations = loc_data