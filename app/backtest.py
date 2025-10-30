import pandas as pd
import matplotlib.pyplot as plt
from .strategies.sma_cross import SmaCross
from .strategies.rsi_reversion import RsiReversion
from .portfolio import backtest_long_only

def load_csv(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    # required columns: timestamp,open,high,low,close,volume
    df = df.dropna().reset_index(drop=True)
    return df

def run_backtest(path: str, strategy_name: str, fee: float, cash: float, plot: bool):
    df = load_csv(path)
    if strategy_name == "sma_cross":
        strat = SmaCross()
    elif strategy_name == "rsi_reversion":
        strat = RsiReversion()
    else:
        raise ValueError("unknown strategy")
    signal = strat.generate(df)
    final_equity, trades, curve = backtest_long_only(df, signal, fee=fee, cash=cash)
    ret = (final_equity - cash) / cash * 100
    print(f"Final equity: {final_equity:.2f} (return {ret:.2f}%)  trades: {len(trades)}")
    if plot:
        plt.figure()
        plt.plot(curve.values)
        plt.title("Equity Curve")
        plt.xlabel("Bars")
        plt.ylabel("Equity")
        plt.show()
