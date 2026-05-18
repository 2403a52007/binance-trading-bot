import logging
from bot.client import client

def place_order(symbol, side, order_type, quantity, price=None):

    try:

        logging.info(f"Request -> {symbol} {side} {order_type}")

        if order_type == "MARKET":

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity
            )

        else:

            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=order_type,
                quantity=quantity,
                price=price,
                timeInForce='GTC'
            )

        logging.info(f"Response -> {order}")

        return order

    except Exception as e:

        logging.error(str(e))

        return {"error": str(e)}