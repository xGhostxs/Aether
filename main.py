from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.responses import HTMLResponse
import pathlib

app = FastAPI()

class ConnectionManager:
    def __init__(self):
        # Sadece aktif bağlantıları tutacağımız liste
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        # Sadece 2 kişinin bağlanmasına izin veriyoruz
        if len(self.active_connections) >= 2:
            await websocket.close(code=1008) # Politika ihlali kodu
            return False
        
        await websocket.accept()
        self.active_connections.append(websocket)
        return True

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str, sender: WebSocket):
        # Mesajı gönderen hariç odadaki diğer kişiye ilet
        for connection in self.active_connections:
            if connection != sender:
                await connection.send_text(message)

manager = ConnectionManager()

@app.get("/")
async def get():
    # Aynı dizindeki index.html dosyasını frontend olarak döndürür
    html_content = pathlib.Path("index.html").read_text(encoding="utf-8")
    return HTMLResponse(html_content)

@app.websocket("/ws/{client_name}")
async def websocket_endpoint(websocket: WebSocket, client_name: str):
    is_connected = await manager.connect(websocket)
    if not is_connected:
        return # Kapasite doluysa fonksiyonu sonlandır

    try:
        # Yeni biri katıldığında diğer kişiye haber ver
        await manager.broadcast(f"Sistem: {client_name} sohbete katıldı.", websocket)
        
        while True:
            # Kullanıcıdan gelen mesajı bekle
            data = await websocket.receive_text()
            # Mesajı isimle birlikte diğer kişiye ilet
            await manager.broadcast(f"{client_name}: {data}", websocket)
            
    except WebSocketDisconnect:
        manager.disconnect(websocket)
        await manager.broadcast(f"Sistem: {client_name} sohbetten ayrıldı.", websocket)
