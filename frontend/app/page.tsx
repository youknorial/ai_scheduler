import Link from "next/link";

/**
 * Phase 1で利用できる目標管理画面への入口を表示する。
 *
 * @returns ダッシュボードの最小画面。
 * @throws 例外は送出しない。
 * @example
 * <Home />
 */
export default function Home() {
  return (
    <main className="mx-auto grid max-w-6xl gap-6 px-5 py-10">
      <section className="max-w-2xl">
        <p className="mb-3 text-sm font-semibold text-coral">Phase 1</p>
        <h1 className="text-4xl font-bold tracking-normal text-ink">長期目標を登録する</h1>
        <p className="mt-4 text-base leading-7 text-ink/75">
          まずは目標の一覧と追加だけを扱います。ここに登録した目標が、次のPhaseで日々のスケジュール生成に使われます。
        </p>
        <Link
          className="mt-6 inline-flex items-center rounded-md bg-moss px-5 py-3 text-sm font-bold text-white shadow-soft transition hover:bg-moss/90"
          href="/goals"
        >
          目標を開く
        </Link>
      </section>
    </main>
  );
}
