
import requests

URL = 'https://api.practicesoftwaretesting.com/products'

r = requests.get(URL, timeout=10)
status_code = r.status_code
# r = r.json()
print(f'Status code: {status_code}, Total: {r.json()["total"]}')