import enum


class UserRole(str,enum.Enum):
    MERCHANT = "merchant"
    CUSTOMER = "customer"
    ADMIN = "admin"