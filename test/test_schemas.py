from pydantic import ValidationError
from decimal import Decimal
from RE_AImanager.app.schemas.receipt import LineItem, ReceiptData 
import pytest
import datetime


def test_LineItem_schema():
    # Test LineItem schema
    line_item = LineItem(
        description="Test Item",
        quantity=10,
        unit_price=100.50,
        amount=1000.0
    )
    assert line_item.description == "Test Item"
    assert line_item.quantity == 10
    assert line_item.unit_price == 100.50
    assert line_item.amount == 1000.0

def test_ReceiptData_schema():
    # Test ReceiptData schema
    receipt_data = ReceiptData(
        merchant_name="Test Merchant",
        date=datetime.date(2023, 1, 1),
        sub_total=1000.50,
        total_amount=1100.50,
        tax_amount=100.10,
        currency="USD",
        line_items=[LineItem(description="hamley's Toy", quantity=10, unit_price=10.0, amount=100.0)]
    )
    assert receipt_data.merchant_name == "Test Merchant"
    assert receipt_data.date == datetime.date(2023, 1, 1)
    assert receipt_data.sub_total == Decimal("1000.50")
    assert receipt_data.total_amount == Decimal("1100.50")
    assert receipt_data.tax_amount == Decimal("100.10")
    assert receipt_data.currency == "USD"
    assert len(receipt_data.line_items) == 1

def test_invalid_date():
    with pytest.raises(ValidationError):
        ReceiptData(
            date="not a date"
        )
def test_decimal_precision():
    item = LineItem(description="Pen", quantity=1, unit_price="0.10", amount="0.30")
    assert item.unit_price == Decimal("0.10")
    assert item.amount == Decimal("0.30")
    assert isinstance(item.unit_price, Decimal)