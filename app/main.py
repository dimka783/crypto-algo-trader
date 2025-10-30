import argparse
from .backtest import run_backtest
from .live import run_live
from .config import settings

def main():
    parser = argparse.ArgumentParser(description="Crypto Algo Trader")
    sub = parser.add_subparsers(dest="cmd", required=True)

    bt = sub.add_parser("backtest")
    bt.add_argument("--data", required=True)
    bt.add_argument("--strategy", required=True, choices=["sma_cross","rsi_reversion"])
    bt.add_argument("--fee", type=float, default=settings.fee)
    bt.add_argument("--cash", type=float, default=settings.cash)
    bt.add_argument("--plot", action="store_true")

    lv = sub.add_parser("live")
    lv.add_argument("--symbol", required=True)
    lv.add_argument("--timeframe", default="1m")
    lv.add_argument("--strategy", required=True, choices=["sma_cross","rsi_reversion"])

    args = parser.parse_args()

    if args.cmd == "backtest":
        run_backtest(args.data, args.strategy, fee=args.fee, cash=args.cash, plot=args.plot)
    elif args.cmd == "live":
        run_live(args.symbol, args.timeframe, args.strategy)

if __name__ == "__main__":
    main()
