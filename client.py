from binance.client import Client
import time

API_KEY = "9cARNkIiEZQM2X04wTl1CmGf5BbMnHdhs7KfiLXzCgrgx7IcXUM9e6TTgC6D4hLE"
API_SECRET = "87EVQxSv52bVlXs8oOyI92qzO5ePJTYCvwTMJsQuwoq6v8ZFkJ8dO9y52EzKiGm5"

client = Client(
    API_KEY,
    API_SECRET,
    testnet=True
)

client.FUTURES_URL = "https://testnet.binancefuture.com/fapi"

server_time = client.get_server_time()

system_time = int(time.time() * 1000)

client.timestamp_offset = server_time['serverTime'] - system_time