from pydantic import BaseModel, Field
from typing import Literal
from datetime import datetime

class TransactionInput(BaseModel):
    transaction_id: str = Field(min_length=3, max_length=80)
    customer_id: str = Field(min_length=2, max_length=80)
    amount: float = Field(gt=0, le=10000000)
    transaction_type: Literal['Payment','Transfer','Refund','Withdrawal'] = 'Payment'
    payment_method: Literal['Card','UPI','Net Banking','Wallet'] = 'Card'
    location: str = Field(min_length=2, max_length=100)
    device_id: str = Field(min_length=2, max_length=100)
    transaction_time: datetime
    previous_frequency: int = Field(ge=0, le=500)

class ActionInput(BaseModel):
    action: Literal['Approve','Review','Block']
