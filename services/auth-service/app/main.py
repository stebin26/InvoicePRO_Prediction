from fastapi import FastAPI

app = FastAPI(title="Auth Service")

users = {
    "admin": "admin123",
    "finance": "finance123"
}

@app.post("/login")
def login(credentials: dict):
    username = credentials.get("username")
    password = credentials.get("password")

    if users.get(username) == password:
        return {"token": f"fake-jwt-token-for-{username}"}

    return {"error": "Invalid credentials"}
