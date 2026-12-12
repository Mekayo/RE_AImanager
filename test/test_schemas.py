# test code 
import pytest
from app.schemas import LineItem, ReceiptData 
import datetime

def test_schema():
    # Test LineItem schema
    line_item = LineItem(
        description="Test Item",
        quantity=10,
        unit_price=100.0,
        amount=1000.0
    )
    assert line_item.description == "Test Item"
    assert line_item.quantity == 10
    assert line_item.unit_price == 100.0
    assert line_item.amount == 1000.0

    # Test ReceiptData schema
    receipt_data = ReceiptData(
        merchant_name="Test Merchant",
        date=datetime.date(2023, 1, 1),
        sub_total=1000.0,
        total_amount=1100.0,
        tax_amount=100.0,
        currency="USD"
    )
    assert receipt_data.merchant_name == "Test Merchant"
    assert receipt_data.date == datetime.date(2023, 1, 1)
    assert receipt_data.sub_total == 1000.0
    assert receipt_data.total_amount == 1100.0
    assert receipt_data.tax_amount == 100.0
    assert receipt_data.currency == "USD"   