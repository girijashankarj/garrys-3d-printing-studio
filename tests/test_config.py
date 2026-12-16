import json
from pathlib import Path

def test_example_config_is_valid():
    cfg=json.loads(Path(__file__).parents[1].joinpath("examples/rangoli_petg.json").read_text())
    assert cfg["plate"]["width_mm"] == 180
    assert cfg["filament"]["material"] == "PETG"
