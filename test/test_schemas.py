from pydantic import ValidationError
from decimal import Decimal
from app.schemas.receipt import LineItem, ReceiptData
import pytest
import datetime
import uuid


def test_LineItem_schema():
    line_item = LineItem(
        id=uuid.uuid4(),
        receipt_id=uuid.uuid4(),
        description="Test Item2",
        quantity=Decimal("10"),
        unit_price=Decimal("100.50"),
        amount=Decimal("1005.00"),
    )
    assert line_item.description == "Test Item2"
    assert line_item.quantity == Decimal("10")
    assert line_item.unit_price == Decimal("100.50")
    assert line_item.amount == Decimal("1005.00")


def test_ReceiptData_schema():
    receipt_id = uuid.uuid4()
    receipt_data = ReceiptData(
        id=receipt_id,
        userid=uuid.uuid4(),
        merchant_name="Test Merchant2",
        date=datetime.date(2023, 1, 1),
        sub_total=Decimal("1000.50"),
        total_amount=Decimal("1100.60"),
        tax_amount=Decimal("100.10"),
        currency="USD",
        line_items=[
            LineItem(
                id=uuid.uuid4(),
                receipt_id=receipt_id,
                description="hamley's Toy",
                quantity=Decimal("10"),
                unit_price=Decimal("10.00"),
                amount=Decimal("100.00"),
            )
        ],
    )
    assert receipt_data.merchant_name == "Test Merchant2"
    assert receipt_data.date == datetime.date(2023, 1, 1)
    assert receipt_data.sub_total == Decimal("1000.50")
    assert receipt_data.total_amount == Decimal("1100.60")
    assert receipt_data.tax_amount == Decimal("100.10")
    assert receipt_data.currency == "USD"
    assert len(receipt_data.line_items) == 1


def test_invalid_date():
    with pytest.raises(ValidationError) as exc_info:
        ReceiptData(
            id=uuid.uuid4(),
            userid=uuid.uuid4(),
            date="not a date",
        )
    assert any(err["loc"] == ("date",) for err in exc_info.value.errors())


def test_decimal_precision():
    item = LineItem(
        id=uuid.uuid4(),
        receipt_id=uuid.uuid4(),
        description="Pen",
        quantity=1,
        unit_price="0.10",
        amount="0.10",
    )
    assert item.unit_price == Decimal("0.10")
    assert item.amount == Decimal("0.10")
    assert isinstance(item.unit_price, Decimal)