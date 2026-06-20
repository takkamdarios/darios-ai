import { useCallback, useEffect, useRef, useState } from "react";
import type { AssistantState } from "../types";
import { STATE_LABELS } from "../types";

export function useAssistantState() {
  const [state, setState] = useState<AssistantState>("idle");
  const [message, setMessage] = useState(STATE_LABELS.idle);

  const setAssistantState = useCallback(
    (next: AssistantState, customMessage?: string) => {
      setState(next);
      setMessage(customMessage ?? STATE_LABELS[next]);
    },
    []
  );

  const animateSequence = useCallback(
    async (steps: Array<{ state: AssistantState; delay: number; message?: string }>) => {
      for (const step of steps) {
        setAssistantState(step.state, step.message);
        await new Promise((r) => setTimeout(r, step.delay));
      }
    },
    [setAssistantState]
  );

  return { state, message, setAssistantState, animateSequence };
}

export function useStateWebSocket(onState?: (state: AssistantState, message: string) => void) {
  const wsRef = useRef<WebSocket | null>(null);

  useEffect(() => {
    const protocol = window.location.protocol === "https:" ? "wss:" : "ws:";
    const host = window.location.host;
    const ws = new WebSocket(`${protocol}//${host}/ws/state`);
    wsRef.current = ws;

    ws.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        onState?.(data.state, data.message);
      } catch {
        /* ignore */
      }
    };

    return () => ws.close();
  }, [onState]);

  const sendState = useCallback((state: AssistantState, message?: string) => {
    wsRef.current?.send(JSON.stringify({ state, message }));
  }, []);

  return { sendState };
}
