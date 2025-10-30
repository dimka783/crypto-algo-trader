import pandas as pd
from .base import Strategy
from ..indicators import sma

class SmaCross(Strategy):
    name = "sma_cross"

    def __init__(self, fast: int = 20, slow: int = 50):
        self.fast = fast
        self.slow = slow

    def generate(self, df: pd.DataFrame) -> pd.Series:
        f = sma(df['close'], self.fast)
        s = sma(df['close'], self.slow)
        sig = (f > s).astype(int) - (f < s).astype(int)  # 1 long, -1 short, 0 flat
        return sig.fillna(0)
