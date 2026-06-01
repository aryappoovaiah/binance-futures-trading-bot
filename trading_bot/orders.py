from typing import Optional

from .validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_quantity,
    validate_price,
    validate_stop_price,
)


def build_order_payload(symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None, stop_price: Optional[float] = None) -> dict:
    symbol = validate_symbol(symbol)
    side = validate_side(side)
    order_type = validate_order_type(order_type)
    quantity = validate_quantity(quantity)
    if order_type in {"LIMIT", "STOP_LIMIT"}:
        price = validate_price(price, order_type)
    if order_type == "STOP_LIMIT":
        stop_price = validate_stop_price(stop_price, order_type)

    payload = {
        "symbol": symbol,
        "side": side,
        "order_type": order_type,
        "quantity": quantity,
        "price": price if order_type in {"LIMIT", "STOP_LIMIT"} else None,
        "stop_price": stop_price if order_type == "STOP_LIMIT" else None,
    }
    return payload


def format_order_response(response: dict) -> str:
    lines = [
        f"orderId: {response.get('orderId')}",
        f"status: {response.get('status')}",
        f"executedQty: {response.get('executedQty')}",
    ]
    if avg_price := response.get("avgPrice"):
        lines.append(f"avgPrice: {avg_price}")
    if response.get("type"):
        lines.append(f"type: {response.get('type')}")
    if response.get("price"):
        lines.append(f"price: {response.get('price')}")
    if response.get("stopPrice"):
        lines.append(f"stopPrice: {response.get('stopPrice')}")
    return "\n".join(lines)
