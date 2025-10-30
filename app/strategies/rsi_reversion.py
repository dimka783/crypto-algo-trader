import pandas as pd
from .base import Strategy
from ..indicators import rsi

class RsiReversion(Strategy):
    name = "rsi_reversion"

    def __init__(self, low: int = 30, high: int = 70):
        self.low = low
        self.high = high

    def generate(self, df: pd.DataFrame) -> pd.Series:
        r = rsi(df['close'])
        sig = (r < self.low).astype(int) - (r > self.high).astype(int)
        return sig.fillna(0)
