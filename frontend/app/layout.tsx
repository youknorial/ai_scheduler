import type { Metadata } from "next";
import type { ReactNode } from "react";
import Link from "next/link";

import "./globals.css";

export const metadata: Metadata = {
  title: "AI Scheduler",
  description: "ローカルで使うAIスケジュール管理アプリ",
};

/**
 * 全画面で共有するHTML骨格とナビゲーションを提供する。
 *
 * @param props - 子ページを含むReact props。
 * @returns アプリ全体のレイアウト。
 * @throws 例外は送出しない。
 * @example
 * <RootLayout><main /></RootLayout>
 */
export default function RootLayout({ children }: Readonly<{ children: ReactNode }>) {
  return (
    <html lang="ja">
      <body>
        <div className="min-h-screen">
          <header className="border-b border-line bg-paper/90 backdrop-blur">
            <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-4">
              <Link className="text-lg font-bold text-ink" href="/">
                AI Scheduler
              </Link>
              <nav className="flex items-center gap-2 text-sm font-medium">
                <Link className="rounded-md px-3 py-2 text-ink hover:bg-white" href="/goals">
                  目標
                </Link>
              </nav>
            </div>
          </header>
          {children}
        </div>
      </body>
    </html>
  );
}
