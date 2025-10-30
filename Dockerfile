FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["python", "-m", "app.main", "backtest", "--data", "data/BTCUSDT_1h_sample.csv", "--strategy", "sma_cross"]
