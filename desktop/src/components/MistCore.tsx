import type { AssistantState } from "../types";

interface Props {
  state: AssistantState;
  message: string;
}

const CORE_SHAPES: Record<string, string> = {
  idle: "orb-sleep",
  listening: "orb-wave",
  heard: "orb-lantern",
  understanding: "orb-compass",
  searching: "orb-compass",
  thinking: "orb-neural",
  speaking: "orb-pulse",
  executing: "orb-rail",
  warning: "orb-shield",
  completed: "orb-horizon",
};

export function MistCore({ state, message }: Props) {
  const shape = CORE_SHAPES[state] ?? "orb-sleep";

  return (
    <div className={`mist-core ${shape} state-${state}`}>
      <div className="mist-core-rings">
        <span className="ring ring-1" />
        <span className="ring ring-2" />
        <span className="ring ring-3" />
      </div>
      <div className="mist-core-orb" />
      {state === "listening" && (
        <div className="sound-waves">
          {[1, 2, 3, 4, 5].map((i) => (
            <span key={i} className={`wave wave-${i}`} />
          ))}
        </div>
      )}
      {state === "speaking" && (
        <div className="speaking-bars">
          {Array.from({ length: 12 }).map((_, i) => (
            <span key={i} className="bar" style={{ animationDelay: `${i * 0.08}s` }} />
          ))}
        </div>
      )}
      {state === "executing" && <div className="rail-path" />}
      <p className="mist-core-label">Mist Core: {message}</p>
    </div>
  );
}
