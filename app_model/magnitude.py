"""A small teaching extension to the CST1510 Quake Watch demonstration."""

import pandas as pd


class MagnitudeFilter:
    """Keep the cut-off and the rule for applying it in one place."""

    def __init__(self, minimum):
        self.minimum = float(minimum)

    def select(self, records):
        """Keep valid magnitudes at or above the selected minimum."""
        magnitudes = pd.to_numeric(records["mag"], errors="coerce")
        return records.loc[magnitudes >= self.minimum].copy()
