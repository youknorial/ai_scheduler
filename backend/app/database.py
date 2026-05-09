from __future__ import annotations

from collections.abc import Generator
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from .config import get_database_url


class Base(DeclarativeBase):
    """SQLAlchemyモデルが共有する宣言的ベースクラス。"""


def _connect_args(database_url: str) -> dict[str, bool]:
    """SQLite利用時だけスレッド制約を緩める接続オプションを返す。

    Args:
        database_url: SQLAlchemyのデータベースURL。

    Returns:
        `create_engine` に渡す接続オプション。
    """
    if database_url.startswith("sqlite"):
        return {"check_same_thread": False}
    return {}


def ensure_database_directory() -> None:
    """SQLiteファイルを保存するディレクトリを起動前に用意する。"""
    database_url = get_database_url()
    if not database_url.startswith("sqlite:///"):
        return

    database_path = database_url.removeprefix("sqlite:///")
    if database_path == ":memory:":
        return

    Path(database_path).parent.mkdir(parents=True, exist_ok=True)


database_url = get_database_url()
ensure_database_directory()
engine = create_engine(database_url, connect_args=_connect_args(database_url))
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """リクエスト単位でDBセッションを発行し、処理後に必ず閉じる。

    Yields:
        SQLAlchemyの同期Session。
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
