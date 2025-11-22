# server.py
from fastapi import FastAPI, Request

app = FastAPI()

@app.post("/webhook/zalo")
async def zalo_hook(request: Request):
    data = await request.json()
    print("ZALO EVENT:", data)
    return {"status": "ok"}
