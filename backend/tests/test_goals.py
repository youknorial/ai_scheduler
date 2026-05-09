from __future__ import annotations

from collections.abc import Generator

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import create_app


@pytest.fixture()
def client() -> Generator[TestClient, None, None]:
    """インメモリSQLiteで隔離されたAPIテストクライアントを作成する。

    Yields:
        テスト専用DBへ接続するFastAPI TestClient。
    """
    engine = create_engine(
        "sqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    testing_session_local = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    app = create_app()

    def override_get_db() -> Generator[Session, None, None]:
        """テスト専用のDBセッションをFastAPI依存性として提供する。

        Yields:
            インメモリSQLiteへ接続するSQLAlchemy Session。
        """
        db = testing_session_local()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    with TestClient(app) as client:
        yield client


def test_create_and_list_goals(client: TestClient) -> None:
    """目標を作成すると一覧APIから取得できることを確認する。"""
    response = client.post(
        "/api/goals",
        json={
            "title": "TOEIC 800点",
            "description": "毎日少しずつ進める",
            "category": "勉強",
            "deadline": "2026-09-01",
        },
    )

    assert response.status_code == 201
    created = response.json()
    assert created["title"] == "TOEIC 800点"

    list_response = client.get("/api/goals")
    assert list_response.status_code == 200
    goals = list_response.json()
    assert len(goals) == 1
    assert goals[0]["category"] == "勉強"


def test_update_goal_status(client: TestClient) -> None:
    """PATCH APIで目標の状態を更新できることを確認する。"""
    created = client.post(
        "/api/goals",
        json={
            "title": "MVP完成",
            "description": "",
            "category": "仕事",
            "deadline": "2026-06-30",
        },
    ).json()

    response = client.patch(f"/api/goals/{created['id']}", json={"status": "done"})

    assert response.status_code == 200
    assert response.json()["status"] == "done"
