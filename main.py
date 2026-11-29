######################################
#
# Pääohjelma
#
######################################

from storage import load_world
from game import GameManager
from models import Player
from ui_v2 import GameRenderer


def main():

    success, loc_data, item_data = load_world(__file__)
    player = Player("Data", "bridge", [], 0, [])
    if not success:
        if loc_data.get("err", None):
            print(loc_data["err"])
        if item_data.get("err", None):
            print(item_data["err"])
        return

    game_manager = GameManager(item_data, loc_data, player)
    game_manager.is_running = True

    while game_manager.is_running:
        game_manager.call_ui_render()


if __name__ == "__main__":
    main()
