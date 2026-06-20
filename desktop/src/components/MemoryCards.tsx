interface Props {
  cards: string[];
  visible: boolean;
}

export function MemoryCards({ cards, visible }: Props) {
  if (!visible || cards.length === 0) return null;

  return (
    <div className="memory-cards">
      {cards.map((title, i) => (
        <div
          key={title}
          className="memory-card"
          style={{ animationDelay: `${i * 0.15}s` }}
        >
          {title}
        </div>
      ))}
    </div>
  );
}
