from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.models.user import User
from app.models.budget_item import BudgetItem, BudgetCategory
from app.schemas.budget import BudgetItemCreate, BudgetItem as BudgetItemSchema, BudgetEstimate, BudgetResponse, BudgetBreakdown
from app.utils.dependencies import get_current_active_user
from app.services.budget_service import estimate_budget

router = APIRouter(prefix="/api/budget", tags=["Budget"])


@router.post("/estimate", response_model=BudgetResponse)
async def estimate_trip_budget(
    budget_estimate: BudgetEstimate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Estimate budget for a trip."""
    try:
        budget_result = await estimate_budget(
            budget_estimate.source_location,
            budget_estimate.destination_location,
            budget_estimate.start_date,
            budget_estimate.end_date,
            budget_estimate.currency or current_user.preferred_currency,
            db
        )
        
        return budget_result
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error estimating budget: {str(e)}"
        )


@router.post("/items", response_model=BudgetItemSchema, status_code=status.HTTP_201_CREATED)
async def create_budget_item(
    item_data: BudgetItemCreate,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Create a budget item."""
    new_item = BudgetItem(
        user_id=current_user.id,
        **item_data.model_dump()
    )
    
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    
    return new_item


@router.get("/items", response_model=List[BudgetItemSchema])
async def get_budget_items(
    trip_id: int = None,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get budget items for a trip or user."""
    query = db.query(BudgetItem).filter(BudgetItem.user_id == current_user.id)
    
    if trip_id:
        query = query.filter(BudgetItem.trip_id == trip_id)
    
    items = query.all()
    return items


@router.get("/{trip_id}", response_model=BudgetResponse)
async def get_trip_budget(
    trip_id: int,
    current_user: User = Depends(get_current_active_user),
    db: Session = Depends(get_db)
):
    """Get budget breakdown for a trip."""
    items = db.query(BudgetItem).filter(
        BudgetItem.trip_id == trip_id,
        BudgetItem.user_id == current_user.id
    ).all()
    
    if not items:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No budget items found for this trip"
        )
    
    # Calculate breakdown
    breakdown = {
        "transport": sum(item.actual_cost or item.estimated_cost or 0 
                        for item in items if item.category == BudgetCategory.TRANSPORT),
        "accommodation": sum(item.actual_cost or item.estimated_cost or 0 
                           for item in items if item.category == BudgetCategory.ACCOMMODATION),
        "food": sum(item.actual_cost or item.estimated_cost or 0 
                   for item in items if item.category == BudgetCategory.FOOD),
        "attractions": sum(item.actual_cost or item.estimated_cost or 0 
                         for item in items if item.category == BudgetCategory.ATTRACTION),
        "miscellaneous": sum(item.actual_cost or item.estimated_cost or 0 
                         for item in items if item.category == BudgetCategory.MISCELLANEOUS),
    }
    
    total = sum(breakdown.values())
    currency = items[0].currency if items else "USD"
    
    return BudgetResponse(
        trip_id=trip_id,
        breakdown=BudgetBreakdown(
            transport=breakdown["transport"],
            accommodation=breakdown["accommodation"],
            food=breakdown["food"],
            attractions=breakdown["attractions"],
            miscellaneous=breakdown["miscellaneous"],
            total=total,
            currency=currency
        ),
        items=items,
        estimated_total=sum(item.estimated_cost or 0 for item in items),
        actual_total=sum(item.actual_cost or 0 for item in items if item.actual_cost),
        currency=currency
    )

