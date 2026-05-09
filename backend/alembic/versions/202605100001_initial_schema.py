"""初期スキーマを作成する。

Revision ID: 202605100001
Revises:
Create Date: 2026-05-10 00:01:00
"""

from __future__ import annotations

from alembic import op
import sqlalchemy as sa

revision: str = "202605100001"
down_revision: str | None = None
branch_labels: str | None = None
depends_on: str | None = None


def upgrade() -> None:
    """設計書の主要テーブルをSQLite上に作成する。"""
    op.create_table(
        "goals",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("description", sa.Text(), nullable=False),
        sa.Column("category", sa.String(length=50), nullable=False),
        sa.Column("deadline", sa.Date(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_goals_status"), "goals", ["status"], unique=False)

    op.create_table(
        "learning_coefficients",
        sa.Column("category", sa.String(length=50), nullable=False),
        sa.Column("coefficient", sa.Float(), nullable=False),
        sa.Column("sample_count", sa.Integer(), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("category"),
    )

    op.create_table(
        "focus_patterns",
        sa.Column("time_slot", sa.String(length=20), nullable=False),
        sa.Column("category", sa.String(length=50), nullable=False),
        sa.Column("avg_focus", sa.Float(), nullable=False),
        sa.Column("sample_count", sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint("time_slot", "category"),
    )

    op.create_table(
        "subtasks",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("goal_id", sa.Integer(), nullable=False),
        sa.Column("parent_id", sa.Integer(), nullable=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("estimated_minutes", sa.Integer(), nullable=False),
        sa.Column("status", sa.String(length=20), nullable=False),
        sa.Column("order_index", sa.Integer(), nullable=False),
        sa.ForeignKeyConstraint(["goal_id"], ["goals.id"], ondelete="CASCADE"),
        sa.ForeignKeyConstraint(["parent_id"], ["subtasks.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_subtasks_goal_id"), "subtasks", ["goal_id"], unique=False)
    op.create_index(op.f("ix_subtasks_status"), "subtasks", ["status"], unique=False)

    op.create_table(
        "daily_tasks",
        sa.Column("id", sa.Integer(), nullable=False),
        sa.Column("date", sa.Date(), nullable=False),
        sa.Column("subtask_id", sa.Integer(), nullable=True),
        sa.Column("title", sa.String(length=200), nullable=False),
        sa.Column("start_time", sa.Time(), nullable=False),
        sa.Column("end_time", sa.Time(), nullable=False),
        sa.Column("estimated_minutes", sa.Integer(), nullable=False),
        sa.Column("actual_minutes", sa.Integer(), nullable=True),
        sa.Column("completed", sa.Boolean(), nullable=False),
        sa.Column("focus_score", sa.Integer(), nullable=True),
        sa.Column("memo", sa.Text(), nullable=True),
        sa.Column("category", sa.String(length=50), nullable=False),
        sa.ForeignKeyConstraint(["subtask_id"], ["subtasks.id"], ondelete="SET NULL"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(op.f("ix_daily_tasks_date"), "daily_tasks", ["date"], unique=False)


def downgrade() -> None:
    """初期スキーマで作成したテーブルを依存順に削除する。"""
    op.drop_index(op.f("ix_daily_tasks_date"), table_name="daily_tasks")
    op.drop_table("daily_tasks")
    op.drop_index(op.f("ix_subtasks_status"), table_name="subtasks")
    op.drop_index(op.f("ix_subtasks_goal_id"), table_name="subtasks")
    op.drop_table("subtasks")
    op.drop_table("focus_patterns")
    op.drop_table("learning_coefficients")
    op.drop_index(op.f("ix_goals_status"), table_name="goals")
    op.drop_table("goals")
