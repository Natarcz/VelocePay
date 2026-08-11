import enum


class TransactionType(str,enum.Enum):
    DEPOSIT = "deposit"
    WITHDRAW = "withdraw"
    PAYMENT = "payment"
    FEE = "fee"