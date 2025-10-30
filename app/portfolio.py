from dataclasses import dataclass
import pandas as pd
from .indicators import atr

@dataclass
class TradeResult:
    entry_idx: int
    exit_idx: int
    entry_price: float
    exit_price: float
    pnl: float

def backtest_long_only(df: pd.DataFrame, signal: pd.Series, fee: float = 0.0004, cash: float = 10000.0):
    # Простая модель: только лонг, развороты/выход по смене сигнала
    equity = cash
    position = 0.0  # в монетах
    entry_price = None
    trades: list[TradeResult] = []
    equity_curve = []

    for i, row in df.iterrows():
        price = row["close"]
        sig = signal.iloc[i]
        # вход
        if sig == 1 and position == 0:
            # риск-менеджмент: фиксированный % от капитала
            size_value = equity * 0.98  # оставим чуть кэша на комиссии
            size = (size_value / price)
            cost = size * price
            fee_paid = cost * fee
            equity -= (cost + fee_paid)
            position = size
            entry_price = price
        # выход
        elif sig <= 0 and position > 0:
            revenue = position * price
            fee_paid = revenue * fee
            equity += (revenue - fee_paid)
            trades.append(TradeResult(entry_idx=i, exit_idx=i, entry_price=entry_price, exit_price=price, pnl=(price-entry_price)/entry_price))
            position = 0.0
            entry_price = None
        equity_curve.append(equity + position * price)

    # закрываем позицию в конце
    if position > 0:
        price = df.iloc[-1]["close"]
        revenue = position * price
        fee_paid = revenue * fee
        equity += (revenue - fee_paid)
        trades.append(TradeResult(entry_idx=len(df)-1, exit_idx=len(df)-1, entry_price=entry_price, exit_price=price, pnl=(price-entry_price)/entry_price))
        position = 0.0

    curve = pd.Series(equity_curve, index=df.index, name="equity")
    return equity, trades, curve
