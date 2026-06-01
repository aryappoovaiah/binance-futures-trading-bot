import argparse
import os
import sys

from trading_bot.client import BinanceFuturesClient, BinanceApiError
from trading_bot.logging_config import get_logger
from trading_bot.orders import build_order_payload, format_order_response

logger = get_logger("cli")


def prompt_missing(value, prompt_text):
    if value is None:
        return input(prompt_text).strip()
    return value


def confirm_prompt(prompt_text="Continue with this order? [y/N]: "):
    answer = input(prompt_text).strip().lower()
    return answer in {"y", "yes"}


def parse_args():
    parser = argparse.ArgumentParser(description="Binance Futures Testnet trading bot.")
    parser.add_argument("--symbol", help="Trading symbol (example: BTCUSDT)")
    parser.add_argument("--side", choices=["BUY", "SELL"], help="Order side.")
    parser.add_argument(
        "--order-type",
        choices=["MARKET", "LIMIT", "STOP_LIMIT"],
        help="Order type.",
    )
    parser.add_argument("--quantity", type=float, help="Quantity to trade.")
    parser.add_argument("--price", type=float, help="Price for LIMIT or STOP_LIMIT orders.")
    parser.add_argument("--stop-price", type=float, help="Stop trigger price for STOP_LIMIT orders.")
    parser.add_argument("--api-key", help="Binance Testnet API key.")
    parser.add_argument("--api-secret", help="Binance Testnet API secret.")
    return parser.parse_args()


def main():
    args = parse_args()
    api_key = args.api_key or os.getenv("BINANCE_API_KEY")
    api_secret = args.api_secret or os.getenv("BINANCE_API_SECRET")

    symbol = prompt_missing(args.symbol, "Trading symbol (example: BTCUSDT): ")
    side = prompt_missing(args.side, "Side (BUY or SELL): ")
    order_type = prompt_missing(args.order_type, "Order type (MARKET, LIMIT, STOP_LIMIT): ")
    quantity = args.quantity
    if quantity is None:
        quantity = float(prompt_missing(None, "Quantity: "))
    price = args.price
    stop_price = args.stop_price

    if order_type.upper() == "STOP_LIMIT":
        if price is None:
            price = float(prompt_missing(None, "Limit price: "))
        if stop_price is None:
            stop_price = float(prompt_missing(None, "Stop price: "))
    elif order_type.upper() == "LIMIT" and price is None:
        price = float(prompt_missing(None, "Limit price: "))

    if not api_key or not api_secret:
        print("ERROR: API credentials are required. Set BINANCE_API_KEY and BINANCE_API_SECRET or pass them with --api-key/--api-secret.")
        sys.exit(1)

    try:
        payload = build_order_payload(symbol, side, order_type, quantity, price, stop_price)
    except ValueError as exc:
        print(f"Validation error: {exc}")
        sys.exit(1)

    print("\nOrder request summary")
    print(f"  symbol: {payload['symbol']}")
    print(f"  side: {payload['side']}")
    print(f"  order_type: {payload['order_type']}")
    print(f"  quantity: {payload['quantity']}")
    if payload["price"] is not None:
        print(f"  price: {payload['price']}")
    if payload["stop_price"] is not None:
        print(f"  stop_price: {payload['stop_price']}")

    if not confirm_prompt():
        print("Order cancelled.")
        sys.exit(0)

    client = BinanceFuturesClient(api_key=api_key, api_secret=api_secret)
    try:
        result = client.place_order(
            symbol=payload["symbol"],
            side=payload["side"],
            order_type=payload["order_type"],
            quantity=payload["quantity"],
            price=payload["price"],
            stop_price=payload["stop_price"],
        )
    except BinanceApiError as exc:
        logger.exception("Order placement failed.")
        print(f"Order failed: {exc}")
        sys.exit(1)

    print("\nOrder response received")
    print(format_order_response(result))
    print("\nOrder completed successfully.")


if __name__ == "__main__":
    main()
