from __future__ import annotations

from datetime import date, datetime, time, timezone

from sqlalchemy import Boolean, Date, DateTime, Float, ForeignKey, Integer, String, Text, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Goal(Base):
    """長期目標を表し、日々のタスク生成の起点になる。"""

    __tablename__ = "goals"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200))
    description: Mapped[str] = mapped_column(Text, default="")
    category: Mapped[str] = mapped_column(String(50))
    deadline: Mapped[date] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(20), default="active", index=True)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )

    subtasks: Mapped[list[Subtask]] = relationship(
        back_populates="goal",
        cascade="all, delete-orphan",
    )


class Subtask(Base):
    """目標を実行可能な中タスク・小タスクへ分解した単位。"""

    __tablename__ = "subtasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    goal_id: Mapped[int] = mapped_column(ForeignKey("goals.id", ondelete="CASCADE"), index=True)
    parent_id: Mapped[int | None] = mapped_column(
        ForeignKey("subtasks.id", ondelete="CASCADE"),
        nullable=True,
    )
    title: Mapped[str] = mapped_column(String(200))
    estimated_minutes: Mapped[int] = mapped_column(Integer)
    status: Mapped[str] = mapped_column(String(20), default="todo", index=True)
    order_index: Mapped[int] = mapped_column(Integer, default=0)

    goal: Mapped[Goal] = relationship(back_populates="subtasks")
    parent: Mapped[Subtask | None] = relationship(remote_side=[id], back_populates="children")
    children: Mapped[list[Subtask]] = relationship(back_populates="parent")
    daily_tasks: Mapped[list[DailyTask]] = relationship(back_populates="subtask")


class DailyTask(Base):
    """特定日の時間枠に配置されたタスクと実績を記録する。"""

    __tablename__ = "daily_tasks"

    id: Mapped[int] = mapped_column(primary_key=True)
    date: Mapped[date] = mapped_column(Date, index=True)
    subtask_id: Mapped[int | None] = mapped_column(
        ForeignKey("subtasks.id", ondelete="SET NULL"),
        nullable=True,
    )
    title: Mapped[str] = mapped_column(String(200))
    start_time: Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    estimated_minutes: Mapped[int] = mapped_column(Integer)
    actual_minutes: Mapped[int | None] = mapped_column(Integer, nullable=True)
    completed: Mapped[bool] = mapped_column(Boolean, default=False)
    focus_score: Mapped[int | None] = mapped_column(Integer, nullable=True)
    memo: Mapped[str | None] = mapped_column(Text, nullable=True)
    category: Mapped[str] = mapped_column(String(50))

    subtask: Mapped[Subtask | None] = relationship(back_populates="daily_tasks")


class LearningCoefficient(Base):
    """カテゴリごとの見積もり時間と実績時間の差を学習した係数。"""

    __tablename__ = "learning_coefficients"

    category: Mapped[str] = mapped_column(String(50), primary_key=True)
    coefficient: Mapped[float] = mapped_column(Float, default=1.0)
    sample_count: Mapped[int] = mapped_column(Integer, default=0)
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
    )


class FocusPattern(Base):
    """時間帯とカテゴリの組み合わせごとの平均集中度を保持する。"""

    __tablename__ = "focus_patterns"

    time_slot: Mapped[str] = mapped_column(String(20), primary_key=True)
    category: Mapped[str] = mapped_column(String(50), primary_key=True)
    avg_focus: Mapped[float] = mapped_column(Float, default=3.0)
    sample_count: Mapped[int] = mapped_column(Integer, default=0)
