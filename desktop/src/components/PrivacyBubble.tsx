import type { PrivacyInfo } from "../types";

interface Props {
  privacy: PrivacyInfo | null;
}

export function PrivacyBubble({ privacy }: Props) {
  if (!privacy) return null;

  return (
    <div className="privacy-bubble">
      <span className="privacy-dot" />
      <div>
        <strong>Privacy Mode: {privacy.privacy_mode}</strong>
        <span>Internet: {privacy.internet}</span>
        <span>Data leaves PC: {privacy.data_leaves_pc}</span>
      </div>
    </div>
  );
}
