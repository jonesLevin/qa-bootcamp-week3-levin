
import requests
import pytest

URL = "https://api.practicesoftwaretesting.com"

# Helper function
def get_first_product_id():
    response = requests.get(f"{URL}/products", timeout=10)
    assert response.status_code == 200
    return response.json()["data"][0]["id"]

# Test for cleanup

def test_add_product_to_cart(cart):
    # Verify we have the correct fixture
    print("cart id:", cart)

    product_id = get_first_product_id()

    add = requests.post(
        f"{URL}/carts/{cart}",
        data={"product_id": product_id, "quantity": 2},
        timeout=10,
    )
    assert add.status_code == 200, add.text

    get = requests.get(f"{URL}/carts/{cart}", timeout=10)
    assert get.status_code == 200

    # at the end of test_add_product_to_cart
    assert requests.delete(f"{URL}/carts/{cart}", timeout=10).status_code in (200, 204)
    assert requests.get(f"{URL}/carts/{cart}", timeout=10).status_code == 404


# @pytest.mark.xfail(strict=True, reason="Environment configuration error")
def test_missing_quantity_is_rejected(cart):
    # Verify we have the correct fixture
    print("cart id:", cart)

    product_id = get_first_product_id()

    response = requests.post(
        f"{URL}/carts/{cart}",
        json={"product_id": product_id},
        headers={"Accept": "application/json"},
        timeout=10,
    )
    assert response.status_code == 422