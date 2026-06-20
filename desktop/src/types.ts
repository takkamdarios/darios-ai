export type AssistantState =
  | "idle"
  | "listening"
  | "heard"
  | "understanding"
  | "searching"
  | "thinking"
  | "speaking"
  | "executing"
  | "warning"
  | "completed";

export type Character =
  | "assistant"
  | "architect"
  | "atlassian"
  | "security"
  | "code"
  | "teacher"
  | "executive";

export interface ChatResponse {
  reply: string;
  character: Character;
  state: AssistantState;
  memory_cards: string[];
  decision_lantern?: {
    understood: string;
    best_action: string;
    risk: string;
    need_confirmation: boolean;
  };
  risk_assessment?: {
    risky: boolean;
    level: string;
    reasons: string[];
    recommendation: string;
  };
  council?: Array<{
    character: string;
    direction: string;
    response: string;
  }>;
}

export interface SystemStatus {
  ollama: boolean;
  chroma: boolean;
  postgres: boolean;
  redis: boolean;
  privacy_mode: string;
  model: string;
  state: AssistantState;
  character: Character;
}

export interface PrivacyInfo {
  privacy_mode: string;
  internet: string;
  data_leaves_pc: string;
  message: string | null;
}

export const STATE_LABELS: Record<AssistantState, string> = {
  idle: "Standing above the mist",
  listening: "Listening...",
  heard: "I heard you.",
  understanding: "Interpreting your request...",
  searching: "Searching your knowledge...",
  thinking: "Choosing the best approach...",
  speaking: "Answering...",
  executing: "Performing action...",
  warning: "This action may be risky.",
  completed: "Done. The mist is clear.",
};

export const CHARACTER_LABELS: Record<Character, string> = {
  assistant: "Personal Assistant",
  architect: "The Architect",
  atlassian: "Atlassian Strategist",
  security: "Security Guardian",
  code: "Code Companion",
  teacher: "The Teacher",
  executive: "Executive Advisor",
};

export const SKILLS: Character[] = [
  "architect",
  "atlassian",
  "code",
  "security",
  "teacher",
  "executive",
];
