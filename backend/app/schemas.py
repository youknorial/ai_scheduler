from __future__ import annotations

from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class GoalBase(BaseModel):
    """目標APIで共通して扱う入力項目を定義する。"""

    title: str = Field(..., min_length=1, max_length=200)
    description: str = ""
    category: str = Field(..., min_length=1, max_length=50)
    deadline: date


class GoalCreate(GoalBase):
    """新規目標作成時に必要な項目を表す。"""


class GoalUpdate(BaseModel):
    """既存目標の一部更新に使う任意項目を表す。"""

    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    category: str | None = Field(default=None, min_length=1, max_length=50)
    deadline: date | None = None
    status: str | None = Field(default=None, pattern="^(active|done|abandoned)$")


class GoalRead(GoalBase):
    """DBから読み出した目標をAPIレスポンスとして返す形を表す。"""

    model_config = ConfigDict(from_attributes=True)

    id: int
    status: str
    created_at: datetime
