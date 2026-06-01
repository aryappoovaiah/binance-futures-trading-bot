import hashlib
import hmac
import logging
import time
from typing import Optional
from urllib.parse import urlencode

import httpx

from .logging_config import get_logger

logger = get_logger(__name__)


class BinanceApiError(Exception):
    pass


class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, base_url: str = "https://testnet.binancefuture.com", timeout: int = 15):
        self.api_key = api_key.strip()
        self.api_secret = api_secret.strip()
        self.base_url = base_url.rstrip("/")
        self.session = httpx.Client(base_url=self.base_url, timeout=timeout)

    def _sign(self, payload: dict) -> str:
        query_string = urlencode(payload, doseq=True)
        signature = hmac.new(self.api_secret.encode("utf-8"), query_string.encode("utf-8"), hashlib.sha256).hexdigest()
        return signature

    def place_order(self, symbol: str, side: str, order_type: str, quantity: float, price: Optional[float] = None, stop_price: Optional[float] = None) -> dict:
        order_type = order_type.upper()
        payload = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": "STOP" if order_type == "STOP_LIMIT" else order_type,
            "quantity": str(quantity),
            "timestamp": int(time.time() * 1000),
        }

        if order_type in {"LIMIT", "STOP_LIMIT"}:
            payload["price"] = str(price)
            payload["timeInForce"] = "GTC"
        if order_type == "STOP_LIMIT":
            payload["stopPrice"] = str(stop_price)

        payload["signature"] = self._sign(payload)
        headers = {"X-MBX-APIKEY": self.api_key}

        logger.info("Sending order request: %s", {k: v for k, v in payload.items() if k != "signature"})
        try:
            response = self.session.post("/fapi/v1/order", params=payload, headers=headers)
            response.raise_for_status()
            logger.info("Order response: %s", response.text)
            return response.json()
        except httpx.HTTPStatusError as exc:
            message = exc.response.text or str(exc)
            logger.error("Binance API error: %s", message)
            raise BinanceApiError(message) from exc
        except httpx.RequestError as exc:
            logger.error("Network error during order placement: %s", str(exc))
            raise BinanceApiError(str(exc)) from exc
