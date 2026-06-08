from typing import Dict, Any
from bot.client import BinanceFuturesClient
from bot.logging_config import logger

def place_order(client: BinanceFuturesClient, symbol: str, side: str, order_type: str, quantity: float, price: float = None, stop_price: float = None) -> Dict[str, Any]:
    """
    Places an order on Binance Futures Testnet.
    """
    endpoint = "/fapi/v1/order"
    
    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity
    }

    if order_type == "LIMIT":
        if price is None:
            raise ValueError("Price is required for LIMIT orders.")
        params["price"] = price
        params["timeInForce"] = "GTC"  # Good Till Cancelled

    elif order_type == "STOP_MARKET":
        if stop_price is None:
            raise ValueError("Stop price is required for STOP_MARKET orders.")
        params["triggerPrice"] = stop_price
        params["algoType"] = "CONDITIONAL"
        endpoint = "/fapi/v1/algoOrder"
        
    logger.info(f"Placing {order_type} order for {quantity} {symbol} on side {side}")
    
    return client._request("POST", endpoint, params)
