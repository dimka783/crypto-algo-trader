from dataclasses import dataclass
import pandas as pd

@dataclass
class Signal:
    time: int
    side: str  # 'buy' or 'sell' or 'flat'
    price: float

class Strategy:
    name: str = "base"

    def generate(self, df: pd.DataFrame) -> pd.Series:
        """Return signal series: 1 for long, -1 for short, 0 for flat."""
        raise NotImplementedError
