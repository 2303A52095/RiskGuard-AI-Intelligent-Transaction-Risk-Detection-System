import logging
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from .routes import auth, transactions, analytics, alerts, model
from .services.store import store
from .services.realtime import realtime

logging.basicConfig(level=logging.INFO, format="%(levelname)s | %(name)s | %(message)s")
logger=logging.getLogger("riskguard")
app = FastAPI(title="RiskGuard AI", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173","http://127.0.0.1:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(auth.router,prefix="/api"); app.include_router(transactions.router,prefix="/api"); app.include_router(analytics.router,prefix="/api"); app.include_router(alerts.router,prefix="/api"); app.include_router(model.router,prefix="/api")

@app.on_event("startup")
def startup():
    store.seed()
    logger.info("RiskGuard startup validation passed: %s transactions available",len(store.transactions))

@app.get("/health")
def health(): return {"status":"healthy", "service":"RiskGuard AI"}

@app.get("/api/health")
def api_health(): return {"status":"healthy", "service":"RiskGuard AI", "api":"v1"}

@app.websocket('/api/ws/live')
async def live_events(websocket:WebSocket):
    await realtime.connect(websocket)
    try:
        while True: await websocket.receive_text()
    except WebSocketDisconnect:
        realtime.disconnect(websocket)
