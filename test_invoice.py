from invoice import invoice_total, line_total


def test_line_total():
    assert line_total(3, 2.50) == 7.50


def test_no_discount_no_tax():
    assert invoice_total([(2, 10.00), (1, 5.00)]) == 25.00


def test_ten_percent_discount():
    # $100 with a 10% discount should be $90
    assert invoice_total([(1, 100.00)], discount_percent=10) == 90.00


def test_discount_then_tax():
    # $200 -> 25% off = $150 -> plus 8% tax = $162
    total = invoice_total([(2, 100.00)], discount_percent=25, tax_percent=8)
    assert total == 162.00
