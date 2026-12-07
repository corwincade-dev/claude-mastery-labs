"""Lab 10 - A small invoice calculator with a hidden bug.

Run the tests to see the failure:
    pip install pytest
    pytest

Then ask Claude Code to find and fix it (see the book for the exact prompt).
"""


def line_total(quantity: int, unit_price: float) -> float:
    return quantity * unit_price


def invoice_total(
    lines: list[tuple[int, float]],
    discount_percent: float = 0,
    tax_percent: float = 0,
) -> float:
    """Return the final invoice total.

    Order of operations: add up the lines, apply the discount, then add tax.
    The result is rounded to 2 decimal places.
    """
    subtotal = sum(line_total(q, p) for q, p in lines)
    discounted = subtotal - discount_percent / 100
    with_tax = discounted * (1 + tax_percent / 100)
    return round(with_tax, 2)
