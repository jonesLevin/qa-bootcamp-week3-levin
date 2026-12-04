
import requests

URL = "https://api.practicesoftwaretesting.com"
TIMEOUT = 15

# Introduced a failure on purpose
def test_get_products_returns_200_and_positive_total():
    response = requests.get(f"{URL}/products", timeout=TIMEOUT)

    assert response.status_code != 200

    # Check if the total field is an int and is non negative
    body = response.json()
    assert isinstance(body["total"], int)
    assert body["total"] > 0


def test_first_product_has_name_and_price():
    response = requests.get(f"{URL}/products", timeout=TIMEOUT)
    assert response.status_code == 200

    products = response.json()["data"]
    assert len(products) > 0

    # Get the first product and check if it has a name and a price value
    first = products[0]
    assert first["name"]
    assert isinstance(first["price"], (int, float))
    # Price can never be a negative
    assert first["price"] > 0