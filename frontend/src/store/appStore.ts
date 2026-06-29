import { create } from "zustand";

import { ChatMessage, RuntimeStatus, Song, SongPracticeData } from "../types";

type AppStore = {
  sessionId: string | null;
  songs: Song[];
  messages: ChatMessage[];
  runtimeStatus: RuntimeStatus | null;
  selectedSongId: string | null;
  selectedSongPractice: SongPracticeData | null;
  setSessionId: (sessionId: string) => void;
  setSongs: (songs: Song[]) => void;
  setRuntimeStatus: (runtimeStatus: RuntimeStatus) => void;
  setSelectedSongId: (songId: string | null) => void;
  setSelectedSongPractice: (payload: SongPracticeData | null) => void;
  addMessage: (message: ChatMessage) => void;
};

export const useAppStore = create<AppStore>((set) => ({
  sessionId: null,
  songs: [],
  messages: [],
  runtimeStatus: null,
  selectedSongId: null,
  selectedSongPractice: null,
  setSessionId: (sessionId) => set({ sessionId }),
  setSongs: (songs) => set({ songs }),
  setRuntimeStatus: (runtimeStatus) => set({ runtimeStatus }),
  setSelectedSongId: (selectedSongId) => set({ selectedSongId }),
  setSelectedSongPractice: (selectedSongPractice) => set({ selectedSongPractice }),
  addMessage: (message) =>
    set((state) => ({
      messages: [...state.messages, message],
    })),
}));
