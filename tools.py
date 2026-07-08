import json


DATA_FILE = "data/support_data.json"


def load_support_data():

    with open(
        DATA_FILE,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)


def get_order_status(order_id):

    data = load_support_data()

    order = data["orders"].get(order_id)

    if not order:

        return {
            "status": "error",
            "message": "Order not found"
        }

    return {
        "status": "success",
        "order_id": order_id,
        "order_status": order["status"],
        "product": order["product"]
    }


def get_refund_status(order_id):

    data = load_support_data()

    refund = data["refunds"].get(order_id)

    if not refund:

        return {
            "status": "error",
            "message": "Refund information not found"
        }

    return {
        "status": "success",
        "order_id": order_id,
        "refund_status": refund["status"],
        "amount": refund["amount"],
        "estimated_days": refund["estimated_days"]
    }


def get_customer_details(customer_id):

    data = load_support_data()

    customer = data["customers"].get(
        customer_id
    )

    if not customer:

        return {
            "status": "error",
            "message": "Customer not found"
        }

    return {
        "status": "success",
        "customer_id": customer_id,
        "name": customer["name"],
        "tier": customer["tier"]
    }