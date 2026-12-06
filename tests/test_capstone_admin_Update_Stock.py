import requests
import pytest

BASE_URL = "https://api-with-bugs.practicesoftwaretesting.com"

# Replace with the actual admin credentials for your test environment.
ADMIN_EMAIL = "admin@practicesoftwaretesting.com"
ADMIN_PASSWORD = "welcome01"

# Use a known existing product ID.
PRODUCT_ID = 1 # Product is Combined Pliers

@pytest.mark.parametrize("new_stock",[10,20,0])
def test_admin_can_view_and_update_product_stock(new_stock):

    # Step 1: Authenticate as admin
    login_response = requests.post(
        f"{BASE_URL}/users/login",
        json={
            "email": ADMIN_EMAIL,
            "password": ADMIN_PASSWORD
        },
        timeout=10
    )

    assert login_response.status_code == 200

    token = login_response.json()["access_token"]

    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/json"
    }

    # Step 2: Retrieve product details
    product_response = requests.get(
        f"{BASE_URL}/products/{PRODUCT_ID}",
        headers=headers,
        timeout=10
    )

    assert product_response.status_code == 200

    product_data = product_response.json()

    original_stock = product_data["stock"]

    print(f"Existing Stock for Product {product_data['name']}: {original_stock}")

    # Step 3: Define the new stock quantity
    new_stock = 20

    assert original_stock != new_stock, (
        "Original stock is already 20. Choose another test quantity."
    )

    try:
        # Step 4: Update product stock
        update_response = requests.put(
            f"{BASE_URL}/products/{PRODUCT_ID}",
            headers=headers,
            json={
                "stock": new_stock
            },
            timeout=10
        )

        assert update_response.status_code == 200

        # Step 5: Retrieve product again
        updated_product_response = requests.get(
            f"{BASE_URL}/products/{PRODUCT_ID}",
            headers=headers,
            timeout=10
        )

        assert updated_product_response.status_code == 200

        updated_product = updated_product_response.json()

        # Step 6: Verify stock update persisted
        assert updated_product["stock"] == new_stock, (
            f"Expected stock {new_stock}, "
            f"but got {updated_product['stock']}"
        )
        print(f"Stock successfully updated to {updated_product['stock']} for product {updated_product['name']}.")

    finally:
        # Step 7: Restore original stock
        restore_response = requests.put(
            f"{BASE_URL}/products/{PRODUCT_ID}",
            headers=headers,
            json={
                "stock": original_stock
            },
            timeout=10
        )

        print(f"Original stock restored to {original_stock} for product {product_data['name']}.")
        assert restore_response.status_code == 200
