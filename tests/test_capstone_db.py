def test_every_customer_has_an_email_address(db):
    rows = db.execute("""
        SELECT id, name, email
        FROM customers c 
        WHERE email IS NULL OR TRIM(email) = '';
    """).fetchall()

    assert rows == [], f"{len(rows)} orders have no matching customer: {rows}"
# 

def test_every_order_item_has_an_existing_order(db):
    rows = db.execute("""
        SELECT oi.id, oi.order_id
        FROM order_items oi 
        LEFT JOIN orders o ON o.id = oi.order_id 
        WHERE o.id IS NULL;
    """).fetchall()

    assert rows == [], f"{len(rows)} emails are shared: {rows}"