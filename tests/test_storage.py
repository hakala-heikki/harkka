######################################
#
# Stirage moduulin stressitestit
#
######################################

from storage import load_locations, resolve_data_path, load_world
from models import Location


DATA_PATH = resolve_data_path(__file__)


def test_load_locations():

    success, data = load_locations(DATA_PATH / "map.json")
    data_value = list(data.values())[0]
    assert success
    assert isinstance(data_value, Location)


def test_key_error_locations():
    success, data = load_locations(DATA_PATH / "keyerror_map.json")
    data_value = list(data.values())[0]
    assert not success
    assert isinstance(data_value, str)


def test_load_world():

    success, loc_data, items_data = load_world(__file__)

    assert success
