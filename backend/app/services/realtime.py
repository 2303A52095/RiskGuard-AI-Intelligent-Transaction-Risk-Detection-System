from fastapi import WebSocket
import asyncio

class RealtimeManager:
    def __init__(self): self.connections:list[WebSocket]=[]
    async def connect(self, websocket:WebSocket):
        await websocket.accept(); self.connections.append(websocket)
    def disconnect(self, websocket:WebSocket):
        if websocket in self.connections: self.connections.remove(websocket)
    async def broadcast(self, event:str, payload:dict):
        message={'event':event,'data':payload}; stale=[]
        for connection in self.connections:
            try: await connection.send_json(message)
            except Exception: stale.append(connection)
        for connection in stale: self.disconnect(connection)
realtime=RealtimeManager()
