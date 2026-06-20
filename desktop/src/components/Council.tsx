interface Props {
  council?: Array<{ character: string; direction: string; response: string }>;
}

export function Council({ council }: Props) {
  if (!council?.length) return null;

  return (
    <div className="council">
      <h4>The Council</h4>
      {council.map((c) => (
        <div key={c.character} className="council-member">
          <strong>{c.character}</strong>
          <span className="council-dir">{c.direction}</span>
          <p>{c.response}</p>
        </div>
      ))}
    </div>
  );
}
