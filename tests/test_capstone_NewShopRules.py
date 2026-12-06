
def test_product_prices_are_greater_than_zero(db):

    cursor = db.cursor()

    cursor.execute("""
        SELECT id, name, price
        FROM products
        WHERE price <= 0
    """)

    invalid_products = cursor.fetchall()

    assert len(invalid_products) == 0, (
        f"Found products with zero or negative prices: {invalid_products}"
    )


def test_order_statuses_are_valid_and_case_insensitive(db):

    cursor = db.cursor()

    cursor.execute("""
        SELECT id, status
        FROM orders
        WHERE status IS NULL
           OR LOWER(status) NOT IN (
               'shipped',
               'delivered',
               'pending',
               'cancelled'
           )
    """)

    invalid_orders = cursor.fetchall()

    assert len(invalid_orders) == 0, (
        f"Found orders with invalid statuses: {invalid_orders}"
    )
