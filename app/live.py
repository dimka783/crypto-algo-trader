import time
import ccxt
import pandas as pd
from .strategies.sma_cross import SmaCross
from .strategies.rsi_reversion import RsiReversion
from .config import settings
from .utils import get_logger

log = get_logger("live")

def fetch_ohlcv(ex, symbol: str, timeframe: str = "1m", limit: int = 200) -> pd.DataFrame:
    data = ex.fetch_ohlcv(symbol, timeframe=timeframe, limit=limit)
    df = pd.DataFrame(data, columns=["timestamp","open","high","low","close","volume"])
    return df

def select_strategy(name: str):
    if name == "sma_cross":
        return SmaCross()
    if name == "rsi_reversion":
        return RsiReversion()
    raise ValueError("unknown strategy")

def run_live(symbol: str, timeframe: str, strategy_name: str):
    exchange_class = getattr(ccxt, settings.exchange)
    ex = exchange_class({
        "apiKey": settings.api_key or "",
        "secret": settings.api_secret or "",
        "enableRateLimit": True,
        "options": {"defaultType": "spot"},
    })
    # Попытайся включить testnet если доступно
    if hasattr(ex, "set_sandbox_mode"):
        ex.set_sandbox_mode(settings.paper)

    strat = select_strategy(strategy_name)
    log.info(f"Live started: {symbol} {timeframe} {strategy_name} paper={settings.paper}")
    position = 0.0
    cash = settings.cash

    while True:
        try:
            df = fetch_ohlcv(ex, symbol, timeframe=timeframe, limit=200)
            signal = strat.generate(df).iloc[-1]
            price = float(df['close'].iloc[-1])
            # very naive execution / paper model
            if signal == 1 and position == 0.0:
                size_value = cash * 0.98
                size = size_value / price
                cash -= size_value
                position = size
                log.info(f"BUY @ {price:.2f} size={size:.6f}")
            elif signal <= 0 and position > 0.0:
                revenue = position * price
                cash += revenue
                log.info(f"SELL @ {price:.2f} pnl={(revenue - settings.cash*0.98):.2f}")
                position = 0.0
            time.sleep(10)
        except KeyboardInterrupt:
            log.info("Stop by user")
            break
        except Exception as e:
            log.warning(f"{e}")
            time.sleep(5)
