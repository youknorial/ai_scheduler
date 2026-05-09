export type GoalStatus = "active" | "done" | "abandoned";

export type Goal = {
  id: number;
  title: string;
  description: string;
  category: string;
  deadline: string;
  status: GoalStatus;
  created_at: string;
};

export type GoalCreateInput = {
  title: string;
  description: string;
  category: string;
  deadline: string;
};

/**
 * 環境変数からAPIの基底URLを取得する。
 *
 * @returns バックエンドAPIの基底URL。
 * @throws 例外は送出しない。
 * @example
 * const baseUrl = getApiBaseUrl();
 */
export function getApiBaseUrl(): string {
  return process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://localhost:8000";
}

/**
 * fetchの共通エラーハンドリングを行い、JSONレスポンスを型付きで返す。
 *
 * @param path - APIのパス。
 * @param init - fetchに渡す追加設定。
 * @returns APIレスポンスのJSON。
 * @throws APIが2xx以外を返した場合。
 * @example
 * const goals = await apiFetch<Goal[]>("/api/goals");
 */
export async function apiFetch<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${getApiBaseUrl()}${path}`, {
    ...init,
    headers: {
      "Content-Type": "application/json",
      ...init?.headers,
    },
  });

  if (!response.ok) {
    throw new Error(`API request failed: ${response.status}`);
  }

  if (response.status === 204) {
    return undefined as T;
  }

  return response.json() as Promise<T>;
}

/**
 * 登録済みの目標一覧を取得する。
 *
 * @returns 目標の配列。
 * @throws API通信に失敗した場合。
 * @example
 * const goals = await listGoals();
 */
export async function listGoals(): Promise<Goal[]> {
  return apiFetch<Goal[]>("/api/goals");
}

/**
 * 入力内容から新しい目標を作成する。
 *
 * @param input - 目標作成に必要な入力値。
 * @returns 作成された目標。
 * @throws API通信またはバリデーションに失敗した場合。
 * @example
 * const goal = await createGoal({ title: "MVP", description: "", category: "仕事", deadline: "2026-06-30" });
 */
export async function createGoal(input: GoalCreateInput): Promise<Goal> {
  return apiFetch<Goal>("/api/goals", {
    method: "POST",
    body: JSON.stringify(input),
  });
}
