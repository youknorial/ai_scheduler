from __future__ import annotations

import os


def get_database_url() -> str:
    """SQLiteを標準にしつつ、環境変数でDB接続先を差し替え可能にする。

    Returns:
        SQLAlchemyが利用するデータベースURL。
    """
    return os.getenv("DATABASE_URL", "sqlite:///./data/app.db")


def get_cors_origins() -> list[str]:
    """ローカル開発のフロントエンドからAPIへアクセスできるOrigin一覧を返す。

    Returns:
        CORSで許可するOriginのリスト。
    """
    raw_origins = os.getenv("BACKEND_CORS_ORIGINS", "http://localhost:3000")
    return [origin.strip() for origin in raw_origins.split(",") if origin.strip()]
