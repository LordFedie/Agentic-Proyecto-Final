export type ChatRequest = {
  message: string;
  session_id: string | null;
};

export type ChatResponse = {
  session_id: string;
  response: string;
  route: string;
  runtime_used: "adk" | "local";
  sources: string[];
};

export type ChatMessage = {
  role: "user" | "assistant";
  content: string;
  route: string | null;
  runtimeUsed?: "adk" | "local";
  sources?: string[];
};

export type Song = {
  id: string;
  filename: string;
  path: string;
};

export type SongListResponse = {
  songs: Song[];
};

export type RuntimeStatus = {
  configured_runtime: string;
  active_runtime: "adk" | "local";
  adk_available: boolean;
  adk_error: string | null;
};

export type MidiEvent = {
  note: number;
  start_ms: number;
  duration_ms: number;
  velocity: number;
};

export type SongPracticeData = {
  song_id: string;
  filename: string;
  note_count: number;
  duration_ms: number;
  lowest_note: number | null;
  highest_note: number | null;
  events: MidiEvent[];
};
