from pydantic import BaseModel, Field
from typing import Optional
import datetime
from decimal import Decimal
import uuid

class LineItem(BaseModel):
    id: uuid.UUID
    receipt_id: uuid.UUID
    description: str
    quantity: Optional[Decimal] = None
    unit_price: Optional[Decimal] = None
    amount: Optional[Decimal] = None
 
class ReceiptData(BaseModel):
    id: uuid.UUID
    userid: uuid.UUID
    merchant_name : Optional[str] = None
    date : Optional[datetime.date] = None
    sub_total : Optional[Decimal] = None
    total_amount : Optional[Decimal] = None
    tax_amount : Optional[Decimal] = None
    currency : Optional[str] = Field(default=None, pattern=r"^[A-Z]{3}$")
    line_items: list[LineItem] = Field(default_factory=list)
    