# Crypto Algo Trader (Python)

Небольшой **профессиональный** шаблон алгоритмической торговли криптовалютами:
- Бэктестер по CSV (OHLCV), готовый к экспериментам;
- Две базовые стратегии: **SMA‑Cross** и **RSI‑Reversion**;
- Риск‑менеджмент: фиксированный риск на сделку, стоп‑лосс/тейк‑профит, позиционирование по ATR;
- Бумажная "лайв"‑торговля через **ccxt** (рекомендован тестнет/симуляция);
- Конфиги через `.env` / аргументы CLI; юнит‑тесты; Dockerfile.

> По умолчанию проект работает в **бэктесте** на встроенном сэмпле `data/BTCUSDT_1h_sample.csv`.
> Для реальных бирж ВКЛЮЧАЙ только **paper trading/testnet**. Реальный трейдинг — на твой риск.

## 🚀 Быстрый старт (бэктест)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# Бэктест SMA‑Cross на сэмпле
python -m app.main backtest --data data/BTCUSDT_1h_sample.csv --strategy sma_cross --fee 0.0004
# Бэктест RSI‑Reversion
python -m app.main backtest --data data/BTCUSDT_1h_sample.csv --strategy rsi_reversion --fee 0.0004
```

## 📡 Бумажная (paper) торговля через ccxt (опционально)
```bash
export EXCHANGE=binance
export API_KEY=your_key
export API_SECRET=your_secret
export PAPER=1  # включить paper/testnet режим, если доступен
python -m app.main live --symbol BTC/USDT --timeframe 1m --strategy sma_cross
```
> Настаивай paper/testnet. Реальный режим включай ТОЛЬКО сознательно.

## ⚙️ Параметры CLI
```
backtest:
  --data <path.csv>         CSV с колонками: timestamp,open,high,low,close,volume
  --strategy <name>         sma_cross | rsi_reversion
  --fee <rate>              Комиссия (например 0.0004)
  --cash <amount>           Стартовый кэш (по умолчанию 10000)
  --plot                    Построить график equity (matplotlib)

live:
  --symbol BTC/USDT
  --timeframe 1m|5m|15m|1h...
  --strategy sma_cross|rsi_reversion
```
## 🧪 Тесты
```bash
pytest -q
```

## 🐳 Docker
```bash
docker build -t crypto-algo-trader .
docker run --rm -it -v $PWD/data:/app/data crypto-algo-trader python -m app.main backtest --data data/BTCUSDT_1h_sample.csv --strategy sma_cross
```

## 📄 Лицензия
MIT
