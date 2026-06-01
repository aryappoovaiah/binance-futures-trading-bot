import re
from typing import Optional


def validate_symbol(symbol: str) -> str:
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be provided and be a string.")
    cleaned = symbol.strip().upper()
    if not re.fullmatch(r"[A-Z0-9]{6,12}", cleaned):
        raise ValueError("Symbol must be an uppercase alphanumeric pair like BTCUSDT.")
    return cleaned


def validate_side(side: str) -> str:
    if not side or not isinstance(side, str):
        raise ValueError("Side must be BUY or SELL.")
    cleaned = side.strip().upper()
    if cleaned not in {"BUY", "SELL"}:
        raise ValueError("Side must be BUY or SELL.")
    return cleaned


def validate_order_type(order_type: str) -> str:
    if not order_type or not isinstance(order_type, str):
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT.")
    cleaned = order_type.strip().upper()
    if cleaned not in {"MARKET", "LIMIT", "STOP_LIMIT"}:
        raise ValueError("Order type must be MARKET, LIMIT, or STOP_LIMIT.")
    return cleaned


def validate_quantity(quantity: float) -> float:
    try:
        value = float(quantity)
    except (TypeError, ValueError):
        raise ValueError("Quantity must be a positive number.")
    if value <= 0:
        raise ValueError("Quantity must be greater than zero.")
    return value


def validate_price(price: Optional[float], order_type: str) -> float:
    if order_type in {"LIMIT", "STOP_LIMIT"}:
        if price is None:
            raise ValueError("Price is required for LIMIT and STOP_LIMIT orders.")
        try:
            price_value = float(price)
        except (TypeError, ValueError):
            raise ValueError("Price must be a positive number.")
        if price_value <= 0:
            raise ValueError("Price must be greater than zero.")
        return price_value
    return 0.0


def validate_stop_price(stop_price: Optional[float], order_type: str) -> float:
    if order_type == "STOP_LIMIT":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_LIMIT orders.")
        try:
            stop_price_value = float(stop_price)
        except (TypeError, ValueError):
            raise ValueError("Stop price must be a positive number.")
        if stop_price_value <= 0:
            raise ValueError("Stop price must be greater than zero.")
        return stop_price_value
    return 0.0
