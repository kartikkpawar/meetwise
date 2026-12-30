import { UserButton } from "@clerk/nextjs";
import { auth } from "@clerk/nextjs/server";
import { Suspense } from "react";
import { UserSync } from "./user-sync";

async function DashboardContent() {
  await auth.protect();
  const { userId } = await auth();

  return (
    <main className="min-h-screen bg-[#f6f7fb] px-6 py-10">
      <div className="mx-auto max-w-4xl">
        <header className="flex items-center justify-between rounded-2xl border border-slate-200 bg-white px-6 py-4 shadow-sm">
          <div className="flex items-center gap-3">
            <div className="flex size-10 items-center justify-center rounded-xl bg-indigo-600 text-lg font-bold text-white">
              m
            </div>
            <div>
              <p className="font-semibold text-slate-900">Meetwise</p>
              <p className="text-xs text-slate-500">Authentication test dashboard</p>
            </div>
          </div>
          <UserButton />
        </header>

        <section className="mt-10 rounded-3xl border border-slate-200 bg-white p-8 shadow-sm sm:p-10">
          <div className="inline-flex items-center gap-2 rounded-full bg-emerald-50 px-3 py-1 text-sm font-medium text-emerald-700">
            <span className="size-2 rounded-full bg-emerald-500" />
            Signed in successfully
          </div>
          <h1 className="mt-5 text-3xl font-semibold tracking-tight text-slate-900">
            You’re authenticated.
          </h1>
          <p className="mt-3 max-w-xl text-slate-500">
            Clerk sign-in is working. This page reads your session on the server
            and redirects unauthenticated visitors back to the sign-in screen.
          </p>
          <div className="mt-8 rounded-xl bg-slate-50 p-4">
            <p className="text-xs font-medium uppercase tracking-wide text-slate-400">
              Clerk user ID
            </p>
            <p className="mt-2 break-all font-mono text-sm text-slate-700">{userId}</p>
          </div>
          <UserSync />
        </section>
      </div>
    </main>
  );
}

export default function DashboardPage() {
  return (
    <Suspense fallback={<main className="min-h-screen bg-[#f6f7fb]" />}>
      <DashboardContent />
    </Suspense>
  );
}
