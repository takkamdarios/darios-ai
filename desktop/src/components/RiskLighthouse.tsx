interface Props {
  risk?: {
    risky: boolean;
    level: string;
    reasons: string[];
    recommendation: string;
  };
  onConfirm?: () => void;
  onCancel?: () => void;
}

export function RiskLighthouse({ risk, onConfirm, onCancel }: Props) {
  if (!risk?.risky) return null;

  return (
    <div className="risk-lighthouse">
      <div className="lighthouse-beam" />
      <h4>Risk Lighthouse — {risk.level.toUpperCase()}</h4>
      <ul>
        {risk.reasons.map((r) => (
          <li key={r}>{r}</li>
        ))}
      </ul>
      <p>{risk.recommendation}</p>
      <div className="risk-actions">
        <button type="button" className="btn-danger" onClick={onCancel}>
          Cancel
        </button>
        <button type="button" className="btn-secondary" onClick={onConfirm}>
          Safe analysis
        </button>
      </div>
    </div>
  );
}
