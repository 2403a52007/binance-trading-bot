import argparse
from colorama import Fore
from bot.orders import place_order
from bot.validators import validate_side, validate_order_type
from bot.logging_config import setup_logger

setup_logger()

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True, type=float)
parser.add_argument("--price", required=False, type=float)

args = parser.parse_args()

try:

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)

    if order_type == "LIMIT" and not args.price:
        raise ValueError("Price required for LIMIT order")

    response = place_order(
        symbol=args.symbol.upper(),
        side=side,
        order_type=order_type,
        quantity=args.quantity,
        price=args.price
    )

    if "error" in response:

        print(Fore.RED + "Order Failed")
        print(response)

    else:

        print(Fore.GREEN + "Order Success")

        print("Order ID:", response.get("orderId"))
        print("Status:", response.get("status"))
        print("Executed Qty:", response.get("executedQty"))
        print("Avg Price:", response.get("avgPrice"))

except Exception as e:

    print(Fore.RED + str(e))