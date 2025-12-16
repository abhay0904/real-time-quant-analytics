import asyncio
import json
import websockets
from storage import insert_tick

BINANCE_WS = "wss://stream.binance.com:9443/ws"


async def stream(symbol):
    url = f"{BINANCE_WS}/{symbol.lower()}@trade"

    async with websockets.connect(url) as ws:
        while True:
            msg = json.loads(await ws.recv())

            tick = {
                "timestamp": msg["T"],
                "symbol": symbol.upper(),
                "price": float(msg["p"]),
                "qty": float(msg["q"])
            }

            insert_tick(tick)


async def start_stream(symbols):
    await asyncio.gather(*(stream(sym) for sym in symbols))
