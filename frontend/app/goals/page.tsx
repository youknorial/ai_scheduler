import { GoalManager } from "../../components/GoalManager";

/**
 * 目標一覧と追加フォームを表示する。
 *
 * @returns 目標管理ページ。
 * @throws 例外は送出しない。
 * @example
 * <GoalsPage />
 */
export default function GoalsPage() {
  return (
    <main className="mx-auto max-w-6xl px-5 py-8">
      <GoalManager />
    </main>
  );
}
