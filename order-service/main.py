import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import httpx

app = FastAPI()

USER_SERVICE_URL = os.getenv("USER_SERVICE_URL", "http://user-service:3001")

orders = []


class OrderRequest(BaseModel):
    userId: str
    item: str
    quantity: int


@app.post("/orders", status_code=201)
async def create_order(order: OrderRequest):
    # Cross-service call: validate the user exists before placing the order
    async with httpx.AsyncClient() as client:
        try:
            res = await client.get(f"{USER_SERVICE_URL}/users/{order.userId}")
        except httpx.ConnectError:
            raise HTTPException(status_code=503, detail="Could not reach user-service")

    if res.status_code == 404:
        raise HTTPException(status_code=404, detail=f"User {order.userId} not found")

    user = res.json()
    new_order = {
        "id": f"o{len(orders) + 1}",
        "userId": order.userId,
        "userName": user["name"],
        "item": order.item,
        "quantity": order.quantity,
    }
    orders.append(new_order)
    return new_order


@app.get("/orders")
def get_orders():
    return orders


# Health check — required for Kubernetes liveness probes
@app.get("/health")
def health():
    return {"status": "ok", "service": "order-service"}
