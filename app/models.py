from pydantic import BaseModel, field_validator
from typing import Optional
from decimal import Decimal

class LineItem(BaseModel):
    description: str
    quantity: float
    unit_price: float
    total: float

class InvoiceData(BaseModel):
    vendor_name: str
    vendor_address: Optional[str]
    invoice_numer: str
    due_date: Optional[str]
    line_items: list[LineItem]
    subtotal: float
    tax: Optional[float]
    grand_total: float
    currency: str="USD"
    confidence: float # 0.0 to 1.0
