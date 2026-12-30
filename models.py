"""Four small classes for a garden plan. Fill in every TODO. Keep each method short."""


class Crop:
    """One kind of plant. squares is how many squares a single plant needs."""

    def __init__(self, name, days, season, squares=1):
        self.name = name
        self.days = days
        self.season = season  # "cool" or "warm"
        self.squares = squares


class SeedTray:
    """All the seeds you can pick from."""

    def __init__(self, crops):
        self.crops = list(crops)

    def filter_by_season(self, season):
        """Return the crops in this season."""
        raise NotImplementedError  # TODO

    def quickest_first(self):
        """Return the crops from fewest days to most. Leave self.crops in its original order."""
        raise NotImplementedError  # TODO


class Bed:
    """A grid of squares holding crops."""

    def __init__(self, rows=4, cols=4):
        self.rows = rows
        self.cols = cols
        self.crops = []

    def squares_used(self):
        """Return the total squares taken by every crop in the bed."""
        raise NotImplementedError  # TODO

    def add(self, crop):
        """Add the crop and return True. If it doesn't fit, change nothing and return False."""
        raise NotImplementedError  # TODO


class Plan:
    """A gardener's whole plan: one or more beds."""

    def __init__(self):
        self.beds = []

    def squares_used(self):
        """Return the total across every bed."""
        raise NotImplementedError  # TODO
