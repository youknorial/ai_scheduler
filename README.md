# AI Scheduler

個人ローカル利用を前提にした、AIスケジュール管理アプリです。
Phase 1 では、長期目標を登録・一覧表示できる土台を実装しています。

## 構成

- `backend/`: FastAPI + SQLAlchemy + SQLite
- `frontend/`: Next.js App Router + TypeScript + Tailwind CSS
- `docker-compose.yml`: バックエンドとフロントエンドの同時起動

## 起動

```bash
cp .env.example .env
docker compose up --build
```

起動後は以下にアクセスします。

- フロントエンド: http://localhost:3000/goals
- バックエンドAPI: http://localhost:8000/docs

## バックエンド単体

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -e ".[dev]"
alembic upgrade head
uvicorn app.main:app --reload
```

## フロントエンド単体

```bash
cd frontend
pnpm install
pnpm dev
```

`NEXT_PUBLIC_API_BASE_URL` でバックエンドURLを変更できます。

## Phase 1 の実装範囲

- ディレクトリ構成
- `.env.example`
- Docker構成
- SQLAlchemyモデル
- Alembic初期マイグレーション
- `/api/goals` CRUD
- `/goals` 画面の一覧・追加
