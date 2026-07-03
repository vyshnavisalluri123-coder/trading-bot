from bot.client import get_client
from bot.logging_config import logger

client = get_client()


def place_order(symbol, side, order_type, quantity, price=None):
    """
    Place a MARKET or LIMIT order on Binance Demo Futures.
    """

    params = {
        "symbol": symbol,
        "side": side,
        "type": order_type,
        "quantity": quantity,
        "newOrderRespType": "RESULT"
    }

    if order_type == "LIMIT":
        params["price"] = price
        params["timeInForce"] = "GTC"

    logger.info(f"Order Request: {params}")

    try:
        response = client.post("/fapi/v1/order", params)
        

        logger.info(f"Order Response: {response}")

        if isinstance(response, dict) and "code" in response and response["code"] < 0:
            raise Exception(response)

        return response

    except Exception as e:
        logger.error(f"Order Error: {e}")
        raise