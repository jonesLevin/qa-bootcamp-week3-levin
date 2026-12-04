
# test_cart_api.py
import pytest
import requests

URL = "https://api.practicesoftwaretesting.com"
TIMEOUT = 15

def test_create_cart_returns_201():
    response = requests.post(f"{URL}/carts", timeout=TIMEOUT)
    cart_id = None
    try:
        assert response.status_code == 201

        body = response.json()
        cart_id = body.get("id") 
        assert cart_id, "Response did not contain a cart ID"

        # ID must actually be usable
        follow_up = requests.get(f"{URL}/carts/{cart_id}", timeout=TIMEOUT)
        assert follow_up.status_code == 200
    finally:
        if cart_id:
            requests.delete(f"{URL}/carts/{cart_id}", timeout=TIMEOUT)
        assert requests.get(f"{URL}/carts/{cart_id}", timeout=TIMEOUT).status_code == 404


def test_getting_not_existing_cart_returns_404():
    create = requests.post(f"{URL}/carts", timeout=TIMEOUT)
    assert create.status_code == 201, f"Setup failed: {create.text}"
    cart_id = create.json()["id"]

    # Delete the cart to make ID non existent
    delete = requests.delete(f"{URL}/carts/{cart_id}", timeout=TIMEOUT)
    assert delete.status_code in (204, 200), f"Setup failed: {delete.text}"

    response = requests.get(f"{URL}/carts/{cart_id}", timeout=TIMEOUT)
    assert response.status_code == 404 

# 
@pytest.mark.parametrize("bad_quantity", [0, -1, "abc", 1.5])
def test_add_product_with_invalid_quantity_is_rejected(
    cart, product_id, bad_quantity
):
    response = requests.post(
        f"{URL}/carts/{cart}",
        json={"product_id": product_id, "quantity": bad_quantity},
        timeout=TIMEOUT,
    )


    assert 400 <= response.status_code < 500, response.text

    # Nothing should have been added to the cart
    cart = requests.get(f"{URL}/carts/{cart}", timeout=TIMEOUT)
    assert cart.status_code == 200
    assert cart.json().get("cart_items", []) == []