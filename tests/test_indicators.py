import pandas as pd
from app.indicators import sma, rsi

def test_sma_basic():
    s = pd.Series([1,2,3,4,5])
    out = sma(s, 2)
    assert round(out.iloc[-1], 4) == 4.5

def test_rsi_range():
    s = pd.Series([1,2,3,2,1,2,3,4,3,2,1,2,3])
    r = rsi(s, 14)
    assert 0 <= r.dropna().iloc[-1] <= 100
