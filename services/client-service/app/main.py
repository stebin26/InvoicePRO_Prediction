from fastapi import FastAPI

app = FastAPI(title="Client Service")

clients = []

@app.post("/clients")
def add_client(client: dict):
    clients.append(client)
    return {"msg": "Client added", "client": client}

@app.get("/clients")
def get_clients():
    return clients
