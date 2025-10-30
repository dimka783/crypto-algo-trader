import os
from pydantic import BaseModel
from dotenv import load_dotenv

load_dotenv()

class Settings(BaseModel):
    exchange: str = os.getenv("EXCHANGE", "binance")
    api_key: str | None = os.getenv("API_KEY")
    api_secret: str | None = os.getenv("API_SECRET")
    paper: bool = os.getenv("PAPER", "1") == "1"  # по умолчанию paper/testnet
    fee: float = float(os.getenv("FEE", "0.0004"))
    cash: float = float(os.getenv("CASH", "10000"))

settings = Settings()
