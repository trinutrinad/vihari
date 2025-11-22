from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from app.models.budget_item import BudgetCategory


class BudgetItemBase(BaseModel):
    category: BudgetCategory
    item_name: str
    estimated_cost: Optional[float] = None
    actual_cost: Optional[float] = None
    currency: str = "USD"
    date: Optional[datetime] = None
    notes: Optional[str] = None


class BudgetItemCreate(BudgetItemBase):
    trip_id: Optional[int] = None


class BudgetItem(BudgetItemBase):
    id: int
    trip_id: Optional[int]
    user_id: int
    created_at: datetime
    updated_at: Optional[datetime]

    class Config:
        from_attributes = True


class BudgetEstimate(BaseModel):
    source_location: str
    destination_location: str
    start_date: Optional[datetime] = None
    end_date: Optional[datetime] = None
    currency: str = "USD"
    preferences: Optional[dict] = None  # User preferences for budget calculation


class BudgetBreakdown(BaseModel):
    transport: float
    accommodation: float
    food: float
    attractions: float
    miscellaneous: float
    total: float
    currency: str


class BudgetResponse(BaseModel):
    trip_id: Optional[int] = None
    breakdown: BudgetBreakdown
    items: List[BudgetItem]
    estimated_total: float
    actual_total: Optional[float] = None
    currency: str

