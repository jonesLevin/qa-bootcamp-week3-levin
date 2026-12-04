
import pytest
import sqlite3
import requests
from pathlib import Path


URL = "https://api.practicesoftwaretesting.com"
DATABASE_PATH = Path(__file__).resolve().parent.parent / "data" / "shop.db"


@pytest.fixture
def cart():
    response = requests.post(f"{URL}/carts", timeout=10)
    assert response.status_code == 201, f"Could not create cart: {response.text}"
    cart_id = response.json()["id"]

    yield cart_id

    # Cleanup - Should run whether or not the test passes
    requests.delete(f"{URL}/carts/{cart_id}", timeout=10)
    print(f'Cleanup complete...')

@pytest.fixture
def product_id():
    """Look up a real product ID so a 4xx can't come from a bad product."""
    response = requests.get(f"{URL}/products", timeout=10)
    assert response.status_code == 200, f"Setup failed: {response.text}"
    products = response.json()["data"] 
    assert products, "No products available to use as test data"
    return products[0]["id"]


@pytest.fixture
def db():
    connection = sqlite3.connect(f"file:{DATABASE_PATH}?mode=ro", uri=True)
    
    yield connection
    
    connection.close()