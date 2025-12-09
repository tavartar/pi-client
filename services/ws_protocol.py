# File: services/ws_protocol.py

import asyncio
import websockets
import json

async def ws_client(uri):
    async with websockets.connect(uri) as websocket:
        await websocket.send(json.dumps({ "event": "edge.register", "edge_id": "PI-001" }))
        while True:
            msg = await websocket.recv()
            handle_message(json.loads(msg))

def handle_message(msg):
    print(f"[WS] Received: {msg['event']}")
    # TODO: Handle dispatch
