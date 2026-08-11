import enum


class Currency(str,enum.Enum):
    USD = "USD"
    EUR = "EUR"
    USDT = "USDT"
    BTC = "BTC"