"""Three starter tests. Add your own: one happy path and one edge case for each method."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from models import Bed, Crop, Plan, SeedTray

RADISH = Crop("Radish", 25, "cool")
TOMATO = Crop("Tomato", 50, "warm")
PUMPKIN = Crop("Pumpkin", 100, "warm", squares=2)


def test_quickest_first_leaves_the_tray_alone():
    tray = SeedTray([PUMPKIN, RADISH, TOMATO])
    assert [c.name for c in tray.quickest_first()] == ["Radish", "Tomato", "Pumpkin"]
    assert tray.crops[0].name == "Pumpkin"


def test_a_full_bed_says_no():
    bed = Bed(rows=1, cols=2)
    assert bed.add(RADISH) is True
    assert bed.add(PUMPKIN) is False
    assert bed.squares_used() == 1


def test_an_empty_plan_uses_no_squares():
    assert Plan().squares_used() == 0
