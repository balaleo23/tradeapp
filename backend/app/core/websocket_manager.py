from collections import defaultdict

from fastapi import WebSocket


class WebSocketManager:
    def __init__(self):
        self._connections: dict[str, list[WebSocket]] = defaultdict(list)

    async def connect(self, user_email: str, websocket: WebSocket):
        await websocket.accept()
        self._connections[user_email].append(websocket)

    def disconnect(self, user_email: str, websocket: WebSocket):
        self._connections[user_email].remove(websocket)
        if not self._connections[user_email]:
            del self._connections[user_email]

    async def send(self, user_email: str, message: dict):
        dead = []
        for ws in self._connections.get(user_email, []):
            try:
                await ws.send_json(message)
            except Exception:
                dead.append(ws)
        for ws in dead:
            self._connections[user_email].remove(ws)

    async def broadcast(self, message: dict):
        for email in list(self._connections):
            await self.send(email, message)


ws_manager = WebSocketManager()
