import requests
import pytest
import sqlite3
from pathlib import Path

base_url = "https://api.practicesoftwaretesting.com"

@pytest.fixture
def cart():
	# Creates a cart and provides its ID to tests.
	cart_response = requests.post(f"{base_url}/carts", timeout=10)
	assert cart_response.status_code == 201
	cart_id = cart_response.json()["id"]

	yield cart_id
	
	deleteResponse = requests.delete(f"{base_url}/carts/{cart_id}", timeout=10)
	assert deleteResponse.status_code == 204
	
@pytest.fixture
def db():
	# Locate the database relative to the project root
    db_path = Path(__file__).resolve().parent.parent / "data" / "shop.db"

    # Open database in read-only mode
    connection = sqlite3.connect(
        db_path.as_uri() + "?mode=ro",
        uri=True
    )
    # Pass the connection to the test
    yield connection

    # Close connection after the test
    connection.close()
