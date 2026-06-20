import type { ChatResponse, PrivacyInfo, SystemStatus } from "./types";

const API = "";

export async function sendChat(
  message: string,
  options?: { demo?: boolean; character?: string }
): Promise<ChatResponse> {
  const res = await fetch(`${API}/api/chat`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({
      message,
      demo_mode: options?.demo ?? false,
      character: options?.character ?? null,
    }),
  });
  if (!res.ok) throw new Error("Chat request failed");
  return res.json();
}

export async function fetchSystemStatus(): Promise<SystemStatus> {
  const res = await fetch(`${API}/api/system/status`);
  if (!res.ok) throw new Error("Status request failed");
  return res.json();
}

export async function fetchPrivacy(): Promise<PrivacyInfo> {
  const res = await fetch(`${API}/api/system/privacy`);
  if (!res.ok) throw new Error("Privacy request failed");
  return res.json();
}

export async function uploadDocument(file: File): Promise<void> {
  const form = new FormData();
  form.append("file", file);
  const res = await fetch(`${API}/api/documents/upload`, {
    method: "POST",
    body: form,
  });
  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail ?? "Upload failed");
  }
}

export async function listDocuments(): Promise<
  Array<{ id: string; filename: string; chunks: number; preview: string }>
> {
  const res = await fetch(`${API}/api/documents`);
  if (!res.ok) return [];
  return res.json();
}
