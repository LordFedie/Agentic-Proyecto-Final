import { create } from "zustand";

import { ChatMessage, Song } from "../types";

type AppStore = {
  sessionId: string | null;
  songs: Song[];
  messages: ChatMessage[];
  setSessionId: (sessionId: string) => void;
  setSongs: (songs: Song[]) => void;
  addMessage: (message: ChatMessage) => void;
};

export const useAppStore = create<AppStore>((set) => ({
  sessionId: null,
  songs: [],
  messages: [],
  setSessionId: (sessionId) => set({ sessionId }),
  setSongs: (songs) => set({ songs }),
  addMessage: (message) =>
    set((state) => ({
      messages: [...state.messages, message],
    })),
}));
