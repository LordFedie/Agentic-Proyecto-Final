import axios from "axios";

import { ChatRequest, ChatResponse, RuntimeStatus, SongListResponse, SongPracticeData } from "../types";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL ?? "http://127.0.0.1:8000",
});

export async function fetchSongs(): Promise<SongListResponse> {
  const response = await api.get<SongListResponse>("/songs");
  return response.data;
}

export async function sendChatMessage(payload: ChatRequest): Promise<ChatResponse> {
  const response = await api.post<ChatResponse>("/chat", payload);
  return response.data;
}

export async function fetchRuntimeStatus(): Promise<RuntimeStatus> {
  const response = await api.get<RuntimeStatus>("/runtime/status");
  return response.data;
}

export async function fetchSongPractice(songId: string): Promise<SongPracticeData> {
  const response = await api.get<SongPracticeData>(`/songs/${encodeURIComponent(songId)}/practice`);
  return response.data;
}
