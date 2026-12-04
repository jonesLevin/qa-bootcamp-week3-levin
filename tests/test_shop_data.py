import pytest

@pytest.mark.xfail(strict=True, reason="Some orders are invalid and dont have associated customers")
def test_every_order_has_a_customer(db):
    rows = db.execute("""
        SELECT o.id AS order_id, c.id AS customer_id
        FROM orders o
        LEFT JOIN customers c ON o.customer_id = c.id
        WHERE c.id IS NULL
    """).fetchall()

    assert rows == [], f"{len(rows)} orders have no matching customer: {rows}"


@pytest.mark.xfail(strict=True, reason="Some customers share an email")
def test_no_two_customers_share_an_email(db):
    rows = db.execute("""
        SELECT email, COUNT(*) AS customer_count
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1
    """).fetchall()

    assert rows == [], f"{len(rows)} emails are shared: {rows}"

@pytest.mark.xfail(strict=True, reason="Some orders have quantities less than 1")
def test_every_order_item_has_quantity_of_at_least_1(db):
    rows = db.execute("""
        SELECT * FROM order_items oi WHERE oi.quantity < 1
    """).fetchall()

    assert rows == [], f"{len(rows)} order items have quantity below 1: {rows}"


def test_no_product_has_negative_stock(db):
    (count,) = db.execute("""
        SELECT COUNT(*) FROM products p WHERE p.stock < 0
    """).fetchone()

    # Check that count is zero
    assert count == 0, f"{count} products have negative stock"

# 
@pytest.mark.xfail(strict=True, reason="Some orders have no order items")
def test_every_order_has_at_least_one_item(db):
    rows = db.execute("""
        SELECT o.id AS order_id, o.customer_id, o.status, o.created_at
        FROM orders o
        LEFT JOIN order_items oi ON oi.order_id = o.id
        GROUP BY o.id
        HAVING COUNT(oi.id) = 0
    """).fetchall()

    assert rows == [], f"{len(rows)} orders have no items: {rows}"