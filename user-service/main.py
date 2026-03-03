from fastapi import FastAPI, HTTPException

app = FastAPI()

users = [
    {"id": "u1", "name": "Alice Martin", "email": "alice@example.com"},
    {"id": "u2", "name": "Bob Dupont", "email": "bob@example.com"},
]


@app.get("/users")
def get_users():
    return users


@app.get("/users/{user_id}")
def get_user(user_id: str):
    user = next((u for u in users if u["id"] == user_id), None)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


# Health check — required for Kubernetes liveness probes
@app.get("/health")
def health():
    return {"status": "ok", "service": "user-service"}
