from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.plan import (
    PlanCreate,
    PlanUpdate,
    PlanResponse
)
from app.services.plan_service import PlanService

router = APIRouter(
    prefix="/plans",
    tags=["Plans"]
)


@router.post(
    "",
    response_model=PlanResponse
)
def create_plan(
    request: PlanCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PlanService.create_plan(
        db=db,
        request=request,
        current_user=current_user
    )


@router.get(
    "",
    response_model=list[PlanResponse]
)
def get_all_plans(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PlanService.get_all_plans(
        db=db,
        current_user=current_user
    )


@router.get(
    "/today",
    response_model=list[PlanResponse]
)
def get_today_plans(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PlanService.get_today_plans(
        db=db,
        current_user=current_user
    )


@router.get(
    "/{plan_id}",
    response_model=PlanResponse
)
def get_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PlanService.get_plan(
        db=db,
        plan_id=plan_id,
        current_user=current_user
    )


@router.put(
    "/{plan_id}",
    response_model=PlanResponse
)
def update_plan(
    plan_id: int,
    request: PlanUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PlanService.update_plan(
        db=db,
        plan_id=plan_id,
        request=request,
        current_user=current_user
    )


@router.delete(
    "/{plan_id}"
)
def delete_plan(
    plan_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return PlanService.delete_plan(
        db=db,
        plan_id=plan_id,
        current_user=current_user
    )