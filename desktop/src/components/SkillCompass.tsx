import type { Character } from "../types";
import { CHARACTER_LABELS } from "../types";

interface Props {
  active: Character;
}

const COMPASS: Record<Character, { angle: number; label: string }> = {
  assistant: { angle: 0, label: "Center" },
  architect: { angle: 0, label: "North — DevSecOps" },
  atlassian: { angle: 90, label: "East — Atlassian" },
  teacher: { angle: 180, label: "South — Teaching" },
  security: { angle: 270, label: "West — Security" },
  code: { angle: 45, label: "Code" },
  executive: { angle: 135, label: "Executive" },
};

export function SkillCompass({ active }: Props) {
  const compass = COMPASS[active] ?? COMPASS.assistant;

  return (
    <div className="skill-compass">
      <div
        className="compass-dial"
        style={{ transform: `rotate(${compass.angle}deg)` }}
      >
        <span className="compass-needle" />
      </div>
      <p className="compass-label">{compass.label}</p>
      <p className="compass-mode">{CHARACTER_LABELS[active]}</p>
    </div>
  );
}
