######################################
#
# UI Renderer luokka
#
######################################

try:
    from rich.console import Console, RenderableType, Group
    from rich.console import ConsoleDimensions
    from rich.panel import Panel
    from rich.prompt import Prompt
    from models import Player, Location, Item
    from rich.table import Table
    from rich.columns import Columns
    from rich.text import Text
    from utils import get_stardate
    from rich.style import Style
    from rich.rule import Rule
except ModuleNotFoundError:
    print(f"{"="*30}")
    print("No rich module found, use venv or install globally.")
    print("check install.md for guidance.")
    print(f"{"="*30}")
    raise SystemExit


class GameRenderer:

    def __init__(self, commands, items) -> None:
        self.console = Console()
        self.elements: list[RenderableType] = []
        self. commands = commands or {"help":
                                      {"name":
                                       "help",
                                       "description": ""}}
        self.err_msg: Text | None = None
        self.items: dict[str, Item] = items

    def create_tricorder_data(self, player: Player, location: Location):

        pass

    def get_console_size(self) -> ConsoleDimensions:

        return self.console.size

    def command_prompt(self, msg, choises: list | None = []):

        return Prompt.ask(msg, console=self.console, choices=choises)

    def create_columns(self, col_data: list[RenderableType]):

        return Columns(col_data, expand=True)

    @staticmethod
    def create_styled_str(text_to_style, style) -> Text:
        return Text(text_to_style, style)

    def create_table_layout(self) -> Table:

        grid = Table.grid(expand=True)
        grid.add_column(ratio=1)
        grid.add_column(ratio=1)
        grid.add_column(ratio=1)
        return grid

    def create_room_panel(self, loc: Location) -> Panel:

        data = []
        room_name = Text(loc.name, justify="center", style="yellow")

        location_desc = loc.description.split(".")
        location_desc = Text(".\n".join(location_desc),
                             justify="center")

        exit_data = []
        for key, val in loc.exits.items():
            row = Text(f"{key:8} --> {val}")
            exit_data.append(row)
        data.append(room_name)
        data.append(Rule(style="yellow"))
        data.append(location_desc)
        data.append(Rule(Text("Exits", style="yellow"), style="yellow"))
        data.append(Group(*exit_data))
        data.append(Rule(Text("Items", style="yellow"), style="yellow"))

        items = []
        for item_raw in loc.items:
            item = self.items.get(item_raw, None)
            if item is not None:
                items.append(Text(f"[{item.code}] ({item.icon})"
                                  f"{item.name}"))

        data.append(Group(*items))
        return self.create_panel(Group(*data), "Room info", "Cyan", "",
                                 padding=1)

    def create_help_panel(self) -> Panel:

        cmd_desc = []

        for index, (key, val) in enumerate(self.commands.items()):
            row = f"{key:10} ->> {val.get("usage", "")}"
            if index % 2 == 0:
                styled_row = Text(row, style="gold1")
            else:
                styled_row = Text(row, style="sky_blue1")
            cmd_desc.append(styled_row)

        return self.create_panel(Group(*cmd_desc),
                                 title="Commands", padding=1)

    def create_inventory_panel(self, player: Player) -> Panel:

        inv = []
        data = []
        for item in player.inventory:
            row = f"[{item.code}] ({item.icon}) - {item.name}"
            styled_row = None
            if len(inv) % 2 == 0:
                styled_row = self.create_styled_str(row, "gold1")
            else:
                styled_row = self.create_styled_str(row, "sky_blue1")
            inv.append(styled_row)
            if player.selected_item in item.aliases:
                if len(data) > 0:
                    continue
                data.append("\n")
                selected_item = Text(f"Looked at item {item.name}\n"
                                     f"{item.description}",
                                     justify="center")
                data.append(Rule(Text("Selected item", style="yellow"),
                                 style="yellow"))
                data.append(selected_item)

        inv.extend(data)

        return self.create_panel(Group(*inv), "Inventory", "cyan")

    def create_panel(self, description, title: str,
                     border_style: str = "cyan",
                     subtitle: str = "", padding: int = 0,
                     height=20) -> Panel:

        return Panel(description, title=title,
                     border_style=border_style,
                     subtitle=subtitle, padding=padding, height=height)

    def create_log_panel(self, logs):

        log_data = []
        for index, log in enumerate(logs):
            if index % 2 == 0:
                log_row = Text(log, justify="center", style="gold1")
            else:
                log_row = Text(log, justify="center", style="sky_blue1")
            log_data.append(log_row)

        return self.create_panel(Group(*log_data), "Captains log",
                                 "cyan", padding=1)

    def create_header(self, description: str,
                      text_style: Style | None = None, title: str = "",
                      subtitle: str = ""):

        if text_style is None:
            text_style = Style(color="yellow")

        subtitle = subtitle or get_stardate()
        title = title or "TNG - Text Navigation Game"

        desc = Text(description, style=text_style, justify="center")
        return self.create_panel(desc,
                                 title=title,
                                 subtitle=subtitle, padding=1,
                                 height=5, border_style="orange1")

    def error_screen(self, error_msg, subtitle: str = ""):

        err_panel = self.create_panel(error_msg,
                                      "Error occured", padding=1,
                                      subtitle=subtitle, height=5)
        self.elements.append(err_panel)

    def create_main_screen(self, player: Player, loc: Location,
                           header_text: str = "",
                           inv_panel=False,
                           help_panel=True,
                           logs=[]):
        grid = self.create_table_layout()
        def_header = "USS ENTERPRISE-D (NCC-1701-D) | Data | Score: "
        def_header += str(player.score)
        header_text = header_text or def_header
        header = self.create_header(header_text)

        main_content = [self.create_help_panel() if help_panel else "",
                        self.create_room_panel(loc),
                        (self.create_inventory_panel(player) if
                         inv_panel else self.create_log_panel(logs))]

        grid.add_row(*main_content)
        self.elements.append(header)
        self.elements.append(grid)

    def render_ui(self, screen: str, player: Player | None,
                  location: Location | None, error_msg: str = "",
                  error_subtitle: str = "", inv_panel=False,
                  help_panel=False, logs=[]):

        self.elements = []
        self.clear_console()
        match screen:
            case "main":
                if player is None or location is None:
                    self.error_screen("Player or Location was None")
                else:
                    self.create_main_screen(player, location,
                                            inv_panel=inv_panel,
                                            help_panel=help_panel,
                                            logs=logs)
            case "terminal_size_err":
                err_msg = Text("Please expand your terminal!",
                               justify="center",
                               style="red")
                self.error_screen(err_msg,
                                  subtitle=error_subtitle)
            case _:
                self.error_screen(f"Admiral Picard error: {error_msg}")

        if self.err_msg is not None:
            self.elements.append(self.err_msg)
        self.console.print(Group(*self.elements))
        self.err_msg = None

    def clear_console(self):
        self.console.clear()
