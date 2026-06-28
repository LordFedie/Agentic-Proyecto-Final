export type ChatRequest = {
  message: string;
  session_id: string | null;
};

export type ChatResponse = {
  session_id: string;
  response: string;
  route: string;
  sources: string[];
};

export type ChatMessage = {
  role: "user" | "assistant";
  content: string;
  route: string | null;
};

export type Song = {
  id: string;
  filename: string;
  path: string;
};

export type SongListResponse = {
  songs: Song[];
};
