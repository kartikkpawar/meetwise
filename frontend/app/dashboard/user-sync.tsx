"use client";

import { useAuth } from "@clerk/nextjs";
import { useEffect, useState } from "react";

type SyncedUser = {
  id: number;
  clerk_user_id: string;
  email: string;
  name: string | null;
  avatar_url: string | null;
};

export function UserSync() {
  const { isLoaded, isSignedIn, getToken } = useAuth();
  const [status, setStatus] = useState<"syncing" | "synced" | "error">("syncing");
  const [profile, setProfile] = useState<SyncedUser | null>(null);

  useEffect(() => {
    if (!isLoaded || !isSignedIn) return;

    let cancelled = false;

    async function syncProfile() {
      try {
        const token = await getToken();
        if (!token) throw new Error("Clerk session token unavailable");

        const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";
        const response = await fetch(`${apiUrl}/api/auth/sync`, {
          method: "POST",
          headers: {
            Authorization: `Bearer ${token}`,
            Accept: "application/json",
          },
        });

        if (!response.ok) {
          const errorBody = await response.json().catch(() => null);
          const detail =
            typeof errorBody?.detail === "string"
              ? errorBody.detail
              : response.statusText;
          throw new Error(`User sync failed (${response.status}): ${detail}`);
        }

        const user: SyncedUser = await response.json();
        if (!cancelled) {
          setProfile(user);
          setStatus("synced");
        }
      } catch (error) {
        console.error("Meetwise user sync error:", error);
        if (error instanceof Error && !cancelled) {
          setStatus("error");
        }
        if (!cancelled) setStatus("error");
      }
    }

    void syncProfile();
    return () => {
      cancelled = true;
    };
  }, [getToken, isLoaded, isSignedIn]);

  return (
    <div className="mt-4 rounded-xl bg-slate-50 p-4 text-sm">
      <p className="font-medium text-slate-700">
        {status === "syncing" && "Syncing your profile with Meetwise…"}
        {status === "synced" && "Profile synced with Meetwise"}
        {status === "error" && "Profile sync failed. Check that the backend is running."}
      </p>
      {profile && (
        <p className="mt-2 text-slate-500">
          Database user ID: <span className="font-mono">{profile.id}</span>
          {profile.email ? ` · ${profile.email}` : ""}
        </p>
      )}
    </div>
  );
}
