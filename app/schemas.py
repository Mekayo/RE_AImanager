from pydantic import BaseModel, Field
from typing import Optional
import datetime
from decimal import Decimal

class LineItem(BaseModel):
    description: str
    quantity: Optional[Decimal] = None
    unit_price: Optional[Decimal] = None
    amount: Decimal
 
class ReceiptData(BaseModel):
    merchant_name : Optional[str] = None
    date : Optional[datetime.date] = None
    sub_total : Optional[Decimal] = None
    total_amount : Optional[Decimal] = None
    tax_amount : Optional[Decimal] = None
    currency : Optional[str] = None
    line_items: list[LineItem] = Field(default_factory=list)
    