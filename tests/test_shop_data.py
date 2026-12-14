import pytest


@pytest.mark.xfail(
    strict=True,
    reason="The database contains 3 orders whose customer IDs do not exist.",
)
def test_every_order_has_a_customer(db):
    query = """
        SELECT *
        FROM orders
        WHERE customer_id NOT IN (
            SELECT id
            FROM customers
        );
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} orders referencing "
        "customers that do not exist."
    )


@pytest.mark.xfail(
    strict=True,
    reason="The database contains 2 groups of customers with duplicate email addresses.",
)
def test_no_customers_share_email_addresses(db):
    query = """
        SELECT email, COUNT(*) AS duplicate_count
        FROM customers
        WHERE email IS NOT NULL
        GROUP BY email
        HAVING COUNT(*) > 1;
    """

    violations = db.execute(query).fetchall()

    assert len(violations) == 0, (
        f"Found {len(violations)} duplicate email groups: "
        f"{violations}"
    )
