import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

# Getting the first product from the products endpoint to ensure the product exists
productResponse = requests.get(
        f"{BASE_URL}/products")
PRODUCT_ID = productResponse.json()["data"][0]["id"]


def test_adding_product_to_cart_works(cart):
    print("Cart ID:", cart)

    #assert False, "Intentional failure to test fixture cleanup"

    # Add product to cart
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        json={
            "product_id": PRODUCT_ID,
            "quantity": 2
        },
        timeout=10
    )

    assert response.status_code == 200

    # Retrieve cart contents
    cart_response = requests.get(
        f"{BASE_URL}/carts/{cart}",
        timeout=10
    )

    assert cart_response.status_code == 200

    cart_data = cart_response.json()
    cart_items = cart_data["cart_items"]

    # Confirm product exists in cart
    assert any(
        item["product_id"] == PRODUCT_ID
        for item in cart_items
    )


def test_missing_quantity_is_rejected(cart):
    print("Cart ID:", cart)

    # Send request without quantity

    headers = {
    "Accept": "application/json"
    }
    response = requests.post(
        f"{BASE_URL}/carts/{cart}",
        headers=headers,
        json={
            "product_id": PRODUCT_ID
        },
        timeout=10
    )

    assert response.status_code == 422

    # Check validation message
    error_data = response.json()

    message = error_data.get("message", "")
    errors = error_data.get("errors", {})

    assert (
        "quantity" in message.lower()
        or "quantity" in str(errors).lower()
    )