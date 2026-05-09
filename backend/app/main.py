from __future__ import annotations

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_cors_origins
from .database import ensure_database_directory
from .routers import goals


def create_app() -> FastAPI:
    """アプリ全体の設定とルーター登録を一箇所で行う。

    Returns:
        設定済みのFastAPIアプリケーション。
    """
    ensure_database_directory()

    app = FastAPI(title="AI Scheduler API", version="0.1.0")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=get_cors_origins(),
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(goals.router)

    @app.get("/api/health")
    def health_check() -> dict[str, str]:
        """起動確認用に軽量なヘルスチェック結果を返す。

        Returns:
            APIが応答可能であることを示す辞書。
        """
        return {"status": "ok"}

    return app


app = create_app()
