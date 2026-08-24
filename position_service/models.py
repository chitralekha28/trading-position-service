from typing import Literal

from pydantic import BaseModel, Field


class OrderEvent(BaseModel):
    event_id: str = Field(min_length=1)
    symbol: str = Field(min_length=1)
    transaction_type: Literal["BUY", "SELL"]
    quantity: int = Field(gt=0)