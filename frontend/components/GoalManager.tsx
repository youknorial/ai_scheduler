"use client";

import type { ChangeEvent, FormEvent } from "react";
import { useEffect, useState } from "react";
import { CalendarDays, Plus, RefreshCcw, Target } from "lucide-react";

import { createGoal, Goal, GoalCreateInput, listGoals } from "../lib/api";

const defaultDraft: GoalCreateInput = {
  title: "",
  description: "",
  category: "仕事",
  deadline: "",
};

/**
 * ISO形式の日付を日本語の短い表記に整える。
 *
 * @param value - APIから返る日付文字列。
 * @returns 表示用の日付文字列。
 * @throws 不正な日付文字列が渡された場合。
 * @example
 * formatDate("2026-06-30");
 */
function formatDate(value: string): string {
  return new Intl.DateTimeFormat("ja-JP", {
    year: "numeric",
    month: "short",
    day: "numeric",
  }).format(new Date(value));
}

/**
 * 目標の状態を日本語ラベルに変換する。
 *
 * @param status - 目標の状態。
 * @returns 表示用の状態ラベル。
 * @throws 例外は送出しない。
 * @example
 * statusLabel("active");
 */
function statusLabel(status: Goal["status"]): string {
  const labels: Record<Goal["status"], string> = {
    active: "進行中",
    done: "完了",
    abandoned: "中止",
  };
  return labels[status];
}

type GoalCardProps = {
  goal: Goal;
};

/**
 * 一つの長期目標をカードとして表示する。
 *
 * @param props - 表示対象の目標。
 * @returns 目標カード。
 * @throws 例外は送出しない。
 * @example
 * <GoalCard goal={goal} />
 */
function GoalCard({ goal }: GoalCardProps) {
  return (
    <article className="rounded-lg border border-line bg-panel p-5 shadow-soft">
      <div className="flex items-start justify-between gap-4">
        <div className="min-w-0">
          <p className="text-xs font-bold text-sky">{goal.category}</p>
          <h2 className="mt-2 break-words text-xl font-bold text-ink">{goal.title}</h2>
        </div>
        <span className="shrink-0 rounded-md bg-paper px-2 py-1 text-xs font-bold text-ink/70">
          {statusLabel(goal.status)}
        </span>
      </div>
      {goal.description ? (
        <p className="mt-3 whitespace-pre-wrap break-words text-sm leading-6 text-ink/70">
          {goal.description}
        </p>
      ) : null}
      <div className="mt-5 flex items-center gap-2 text-sm font-semibold text-ink/75">
        <CalendarDays aria-hidden="true" size={16} />
        <time dateTime={goal.deadline}>{formatDate(goal.deadline)}</time>
      </div>
    </article>
  );
}

/**
 * 目標一覧をカードグリッドで表示する。
 *
 * @param goals - 表示する目標配列。
 * @returns 目標カード一覧。
 * @throws 例外は送出しない。
 * @example
 * renderGoalList([goal]);
 */
function renderGoalList(goals: Goal[]) {
  if (goals.length === 0) {
    return (
      <div className="rounded-lg border border-dashed border-line bg-panel/85 p-8 text-center text-sm text-ink/65">
        まだ目標がありません。
      </div>
    );
  }

  return (
    <div className="grid gap-4 md:grid-cols-2">
      {goals.map(renderGoalCard)}
    </div>
  );
}

/**
 * 配列描画用に目標カードへ変換する。
 *
 * @param goal - 表示対象の目標。
 * @returns Reactの目標カード要素。
 * @throws 例外は送出しない。
 * @example
 * goals.map(renderGoalCard);
 */
function renderGoalCard(goal: Goal) {
  return <GoalCard goal={goal} key={goal.id} />;
}

/**
 * 目標の取得、追加、入力状態をまとめて扱うクライアントコンポーネント。
 *
 * @returns 目標管理UI。
 * @throws 例外は送出しない。
 * @example
 * <GoalManager />
 */
export function GoalManager() {
  const [goals, setGoals] = useState<Goal[]>([]);
  const [draft, setDraft] = useState<GoalCreateInput>(defaultDraft);
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState(false);
  const [error, setError] = useState<string | null>(null);

  /**
   * APIから最新の目標一覧を読み込む。
   *
   * @returns 非同期処理の完了を表すPromise。
   * @throws 例外は内部で画面状態に変換する。
   * @example
   * await loadGoals();
   */
  async function loadGoals(): Promise<void> {
    setIsLoading(true);
    setError(null);
    try {
      setGoals(await listGoals());
    } catch {
      setError("目標一覧を取得できませんでした。");
    } finally {
      setIsLoading(false);
    }
  }

  useEffect(() => {
    void loadGoals();
  }, []);

  /**
   * フォーム入力値を指定フィールドへ反映する。
   *
   * @param field - 更新する入力フィールド。
   * @param value - 入力された値。
   * @returns 何も返さない。
   * @throws 例外は送出しない。
   * @example
   * updateDraft("title", "TOEIC 800点");
   */
  function updateDraft(field: keyof GoalCreateInput, value: string): void {
    setDraft((current) => ({ ...current, [field]: value }));
  }

  /**
   * タイトル入力の変更を状態へ反映する。
   *
   * @param event - inputの変更イベント。
   * @returns 何も返さない。
   * @throws 例外は送出しない。
   * @example
   * <input onChange={handleTitleChange} />
   */
  function handleTitleChange(event: ChangeEvent<HTMLInputElement>): void {
    updateDraft("title", event.target.value);
  }

  /**
   * カテゴリ入力の変更を状態へ反映する。
   *
   * @param event - selectの変更イベント。
   * @returns 何も返さない。
   * @throws 例外は送出しない。
   * @example
   * <select onChange={handleCategoryChange} />
   */
  function handleCategoryChange(event: ChangeEvent<HTMLSelectElement>): void {
    updateDraft("category", event.target.value);
  }

  /**
   * 期限入力の変更を状態へ反映する。
   *
   * @param event - inputの変更イベント。
   * @returns 何も返さない。
   * @throws 例外は送出しない。
   * @example
   * <input type="date" onChange={handleDeadlineChange} />
   */
  function handleDeadlineChange(event: ChangeEvent<HTMLInputElement>): void {
    updateDraft("deadline", event.target.value);
  }

  /**
   * 説明入力の変更を状態へ反映する。
   *
   * @param event - textareaの変更イベント。
   * @returns 何も返さない。
   * @throws 例外は送出しない。
   * @example
   * <textarea onChange={handleDescriptionChange} />
   */
  function handleDescriptionChange(event: ChangeEvent<HTMLTextAreaElement>): void {
    updateDraft("description", event.target.value);
  }

  /**
   * 入力された目標をAPIへ送信して一覧に反映する。
   *
   * @param event - formの送信イベント。
   * @returns 非同期処理の完了を表すPromise。
   * @throws 例外は内部で画面状態に変換する。
   * @example
   * <form onSubmit={handleSubmit} />
   */
  async function handleSubmit(event: FormEvent<HTMLFormElement>): Promise<void> {
    event.preventDefault();
    setIsSaving(true);
    setError(null);

    try {
      const created = await createGoal(draft);
      setGoals((current) => [created, ...current]);
      setDraft(defaultDraft);
    } catch {
      setError("目標を追加できませんでした。入力内容を確認してください。");
    } finally {
      setIsSaving(false);
    }
  }

  return (
    <div className="grid gap-6 lg:grid-cols-[360px_1fr]">
      <section className="rounded-lg border border-line bg-panel p-5 shadow-soft">
        <div className="mb-5 flex items-center gap-3">
          <div className="grid size-10 place-items-center rounded-md bg-moss text-white">
            <Target aria-hidden="true" size={20} />
          </div>
          <div>
            <p className="text-xs font-bold text-coral">Goals</p>
            <h1 className="text-2xl font-bold text-ink">目標を追加</h1>
          </div>
        </div>

        <form className="grid gap-4" onSubmit={handleSubmit}>
          <label className="grid gap-2 text-sm font-bold text-ink">
            タイトル
            <input
              className="rounded-md border border-line bg-paper px-3 py-2 font-normal"
              maxLength={200}
              onChange={handleTitleChange}
              required
              type="text"
              value={draft.title}
            />
          </label>
          <label className="grid gap-2 text-sm font-bold text-ink">
            カテゴリ
            <select
              className="rounded-md border border-line bg-paper px-3 py-2 font-normal"
              onChange={handleCategoryChange}
              value={draft.category}
            >
              <option value="仕事">仕事</option>
              <option value="勉強">勉強</option>
              <option value="趣味">趣味</option>
              <option value="習慣">習慣</option>
            </select>
          </label>
          <label className="grid gap-2 text-sm font-bold text-ink">
            期限
            <input
              className="rounded-md border border-line bg-paper px-3 py-2 font-normal"
              onChange={handleDeadlineChange}
              required
              type="date"
              value={draft.deadline}
            />
          </label>
          <label className="grid gap-2 text-sm font-bold text-ink">
            説明
            <textarea
              className="min-h-28 resize-y rounded-md border border-line bg-paper px-3 py-2 font-normal leading-6"
              onChange={handleDescriptionChange}
              value={draft.description}
            />
          </label>
          <button
            className="inline-flex items-center justify-center gap-2 rounded-md bg-moss px-4 py-3 text-sm font-bold text-white transition hover:bg-moss/90 disabled:cursor-not-allowed disabled:bg-ink/35"
            disabled={isSaving}
            type="submit"
          >
            <Plus aria-hidden="true" size={18} />
            {isSaving ? "追加中" : "追加"}
          </button>
        </form>
      </section>

      <section className="grid content-start gap-4">
        <div className="flex flex-wrap items-center justify-between gap-3">
          <div>
            <p className="text-sm font-bold text-coral">{goals.length}件</p>
            <h2 className="text-2xl font-bold text-ink">目標一覧</h2>
          </div>
          <button
            className="inline-flex items-center justify-center gap-2 rounded-md border border-line bg-panel px-3 py-2 text-sm font-bold text-ink transition hover:bg-paper disabled:cursor-not-allowed disabled:text-ink/35"
            disabled={isLoading}
            onClick={loadGoals}
            type="button"
          >
            <RefreshCcw aria-hidden="true" size={16} />
            更新
          </button>
        </div>

        {error ? (
          <div className="rounded-lg border border-coral/30 bg-white p-4 text-sm font-semibold text-coral">
            {error}
          </div>
        ) : null}

        {isLoading ? (
          <div className="rounded-lg border border-line bg-panel p-8 text-center text-sm text-ink/65">
            読み込み中です。
          </div>
        ) : (
          renderGoalList(goals)
        )}
      </section>
    </div>
  );
}
