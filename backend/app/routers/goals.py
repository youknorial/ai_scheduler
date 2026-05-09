from __future__ import annotations

from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Goal
from ..schemas import GoalCreate, GoalRead, GoalUpdate

router = APIRouter(prefix="/api/goals", tags=["goals"])
DbSession = Annotated[Session, Depends(get_db)]


def _get_goal_or_404(goal_id: int, db: Session) -> Goal:
    """指定IDの目標を取得し、存在しない場合は404を返す。

    Args:
        goal_id: 取得対象の目標ID。
        db: SQLAlchemyのDBセッション。

    Returns:
        取得した目標モデル。

    Raises:
        HTTPException: 目標が存在しない場合。
    """
    goal = db.get(Goal, goal_id)
    if goal is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Goal not found")
    return goal


@router.get("", response_model=list[GoalRead])
def list_goals(db: DbSession) -> list[Goal]:
    """作成日の新しい順に目標一覧を返す。

    Args:
        db: SQLAlchemyのDBセッション。

    Returns:
        目標モデルのリスト。
    """
    statement = select(Goal).order_by(Goal.created_at.desc(), Goal.id.desc())
    return list(db.scalars(statement).all())


@router.post("", response_model=GoalRead, status_code=status.HTTP_201_CREATED)
def create_goal(payload: GoalCreate, db: DbSession) -> Goal:
    """入力内容から長期目標を作成する。

    Args:
        payload: 目標作成リクエスト。
        db: SQLAlchemyのDBセッション。

    Returns:
        作成された目標モデル。
    """
    goal = Goal(**payload.model_dump())
    db.add(goal)
    db.commit()
    db.refresh(goal)
    return goal


@router.get("/{goal_id}", response_model=GoalRead)
def read_goal(goal_id: int, db: DbSession) -> Goal:
    """指定IDの目標詳細を返す。

    Args:
        goal_id: 取得対象の目標ID。
        db: SQLAlchemyのDBセッション。

    Returns:
        取得した目標モデル。
    """
    return _get_goal_or_404(goal_id, db)


@router.patch("/{goal_id}", response_model=GoalRead)
def update_goal(goal_id: int, payload: GoalUpdate, db: DbSession) -> Goal:
    """指定IDの目標を入力された項目だけ更新する。

    Args:
        goal_id: 更新対象の目標ID。
        payload: 目標更新リクエスト。
        db: SQLAlchemyのDBセッション。

    Returns:
        更新後の目標モデル。
    """
    goal = _get_goal_or_404(goal_id, db)
    for key, value in payload.model_dump(exclude_unset=True).items():
        setattr(goal, key, value)
    db.commit()
    db.refresh(goal)
    return goal


@router.delete("/{goal_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_goal(goal_id: int, db: DbSession) -> None:
    """指定IDの目標を削除する。

    Args:
        goal_id: 削除対象の目標ID。
        db: SQLAlchemyのDBセッション。
    """
    goal = _get_goal_or_404(goal_id, db)
    db.delete(goal)
    db.commit()
