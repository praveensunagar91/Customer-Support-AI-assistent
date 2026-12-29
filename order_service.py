from fastapi import FastAPI

app = FastAPI()

orders = {
    "ORD1001": {
        "order_id": "ORD1001",
        "product": "Samsung Mobile",
        "status": "Shipped",
        "delivery_date": "2026-12-31"
    },

    "ORD1002": {
        "order_id": "ORD1002",
        "product": "Laptop",
        "status": "Processing",
        "delivery_date": "2027-01-03"
    },

    "ORD1003": {
        "order_id": "ORD1003",
        "product": "Headphones",
        "status": "Delivered",
        "delivery_date": "2026-12-27"
    }
}

@app.get("/orders/{order_id}")
def search_order(order_id):
    order = orders.get(order_id)

    if not order:
        return{
            "found":False,
            "message":"order not found"
        }
    return{
        "found":True,
        "order":order
    }