from fastapi import FastAPI, Request
import json
import datetime

app = FastAPI()

@app.post("/webhook")
async def receive_webhook(request: Request):
    data = await request.json()
    
    # Grava cada evento recebido em um arquivo local
    with open("dados_recebidos.json", "a") as f:
        f.write(json.dumps({
            "timestamp": datetime.datetime.now().isoformat(),
            "payload": data
        }) + "\n")
    
    # Retorna status 201 (exigido pela API)
    return {"status": "ok"}, 201
