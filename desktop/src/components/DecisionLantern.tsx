interface Props {
  lantern?: {
    understood: string;
    best_action: string;
    risk: string;
    need_confirmation: boolean;
  };
}

export function DecisionLantern({ lantern }: Props) {
  if (!lantern) return null;

  return (
    <div className="decision-lantern">
      <h4>Decision Lantern</h4>
      <dl>
        <dt>What I understood</dt>
        <dd>{lantern.understood}</dd>
        <dt>Best action</dt>
        <dd>{lantern.best_action}</dd>
        <dt>Risk</dt>
        <dd>{lantern.risk}</dd>
        <dt>Need confirmation</dt>
        <dd>{lantern.need_confirmation ? "Yes" : "No"}</dd>
      </dl>
    </div>
  );
}
