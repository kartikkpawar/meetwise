import { SignIn } from "@clerk/nextjs";
import { Suspense } from "react";

export default function SignInPage() {
  return (
    <main className="flex min-h-screen items-center justify-center bg-[#f6f7fb] px-4 py-12">
      <div className="w-full max-w-md">
        <div className="mb-8 text-center">
          <div className="mx-auto mb-4 flex size-12 items-center justify-center rounded-2xl bg-indigo-600 text-xl font-bold text-white shadow-lg shadow-indigo-600/20">
            m
          </div>
          <p className="text-sm font-semibold tracking-[0.18em] text-indigo-600 uppercase">
            Meetwise
          </p>
          <h1 className="mt-3 text-3xl font-semibold tracking-tight text-slate-900">
            Welcome back
          </h1>
          <p className="mt-2 text-sm text-slate-500">
            Sign in to pick up where your meetings left off.
          </p>
        </div>

        <div className="flex justify-center">
          <Suspense fallback={<div className="h-80 w-full animate-pulse rounded-xl bg-white" />}>
            <SignIn
              path="/sign-in"
              routing="path"
              signUpUrl="/sign-up"
              fallbackRedirectUrl="/dashboard"
              appearance={{
                elements: {
                  card: "shadow-xl shadow-slate-900/5 border border-slate-200 rounded-2xl",
                  headerTitle: "hidden",
                  headerSubtitle: "hidden",
                  footer: "bg-transparent",
                },
              }}
            />
          </Suspense>
        </div>
        <p className="mt-8 text-center text-xs text-slate-400">
          Secure sign-in powered by Clerk
        </p>
      </div>
    </main>
  );
}
