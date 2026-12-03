import requests

BASE_URL = "https://api.practicesoftwaretesting.com"

def test_get_products_returns_200_and_positive_total():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()
    total = data["total"]

    assert isinstance(total, (int, float))
    assert total > 0


def test_first_product_has_name_and_price():
    response = requests.get(
        f"{BASE_URL}/products",
        timeout=10
    )

    assert response.status_code == 200

    data = response.json()
    products = data["data"]

    assert len(products) > 0

    first_product = products[0]

    assert isinstance(first_product["name"], str)
    assert first_product["name"].strip() != ""

    assert "price" in first_product
    assert first_product["price"] is not None
