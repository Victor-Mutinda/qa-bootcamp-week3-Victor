import requests
import pytest

BASE_URL = "https://api.practicesoftwaretesting.com"

ADMIN_EMAIL = "admin@practicesoftwaretesting.com"
ADMIN_PASSWORD = "welcome01"

USER_EMAIL = "customer@practicesoftwaretesting.com"
USER_PASSWORD = "welcome01"

PRODUCT_ID = "01M93NTCN1DF0A79Q7ZMFQM8G2" # Product is Combined Pliers


@pytest.mark.skip(
    reason=(
        "Blocked by API environment mismatch: the normal API does not expose numeric "
        "stock and the configured product ID is unavailable; cart creation on the "
        "buggy API is unreliable."
    )
)
def test_product_stock_reduces_after_successful_order(cart):

    original_stock = None
    admin_headers = None

    # Step 1: Authenticate as admin
    admin_login = requests.post(
        f"{BASE_URL}/users/login",
        json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        },
        timeout=10
    )

    assert admin_login.status_code == 200

    admin_token = admin_login.json()["access_token"]

    admin_headers = {
        "Authorization": f"Bearer {admin_token}",
        "Accept": "application/json"
    }

    # Step 2: Retrieve original stock
    product_response = requests.get(
        f"{BASE_URL}/products/{PRODUCT_ID}",
        headers=admin_headers,
        timeout=10
    )

    assert product_response.status_code == 200

    original_stock = product_response.json()["stock"]

    try:
        # Step 3: Configure known stock quantity
        initial_stock = 20

        stock_update = requests.put(
            f"{BASE_URL}/products/{PRODUCT_ID}",
            headers=admin_headers,
            json={"stock": initial_stock},
            timeout=10
        )

        assert stock_update.status_code == 200

        # Verify configured stock
        configured_product = requests.get(
            f"{BASE_URL}/products/{PRODUCT_ID}",
            headers=admin_headers,
            timeout=10
        )

        assert configured_product.status_code == 200
        assert configured_product.json()["stock"] == initial_stock

        # Step 4: Authenticate as shopper
        user_login = requests.post(
            f"{BASE_URL}/users/login",
            json={
                "email": USER_EMAIL,
                "password": USER_PASSWORD
            },
            timeout=10
        )

        assert user_login.status_code == 200

        user_data = user_login.json()
        user_token = user_data["access_token"]

        user_headers = {
                    "Authorization": f"Bearer {user_token}",
                    "Accept": "application/json"
                }

    # Retrieve the user_id

        userDetails_response = requests.get(f"{BASE_URL}/users/me",
                                            headers=user_headers,
                                            timeout=10
                                            )
        
    
        user_id = userDetails_response.json()["id"]

        # Step 5: Add product to cart
        ordered_quantity = 2

        cart_response = requests.post(
            f"{BASE_URL}/carts/{cart}",
            json={
                "product_id": PRODUCT_ID,
                "quantity": ordered_quantity
            },
            timeout=10
        )

        assert cart_response.status_code == 200

        # Step 6: Verify payment
        payment_response = requests.post(
            f"{BASE_URL}/payment/check",
            headers=user_headers,
            json={
                "method": "Bank Transfer",
                "account_name": "vic",
                "account_number": "1234567890"
            },
            timeout=10
        )

        assert payment_response.status_code == 200
        assert payment_response.json()["message"] == "Payment was successful"

        # Step 7: Create invoice
        unit_price = float(configured_product.json()["price"])

        invoice_payload = {
            "user_id": user_id,
            "billing_address": "Test street 98",
            "billing_city": "Vienna",
            "billing_state": "KENYAN",
            "billing_country": "Austria",
            "billing_postcode": "90100",
            "total": round(unit_price * ordered_quantity, 2),
            "payment_method": "Bank Transfer",
            "payment_account_name": "vic",
            "payment_account_number": "1234567890",
            "invoice_items": [
                {
                    "product_id": PRODUCT_ID,
                    "unit_price": unit_price,
                    "quantity": ordered_quantity
                }
            ]
        }

        invoice_response = requests.post(
            f"{BASE_URL}/invoices",
            headers=user_headers,
            json=invoice_payload,
            timeout=10
        )

        assert invoice_response.status_code == 201

        invoice_data = invoice_response.json()

        assert invoice_data["id"] is not None
        assert invoice_data["invoice_number"]

        # Step 8: Verify stock deduction
        updated_product_response = requests.get(
            f"{BASE_URL}/products/{PRODUCT_ID}",
            headers=admin_headers,
            timeout=10
        )

        assert updated_product_response.status_code == 200

        updated_stock = updated_product_response.json()["stock"]

        expected_stock = initial_stock - ordered_quantity

        assert updated_stock == expected_stock, (
            f"Expected stock {expected_stock}, "
            f"but got {updated_stock}"
        )

    finally:
        # Step 9: Restore original stock
        if original_stock is not None:
            restore_response = requests.put(
                f"{BASE_URL}/products/{PRODUCT_ID}",
                headers=admin_headers,
                json={"stock": original_stock},
                timeout=10
            )

            assert restore_response.status_code == 200
