import { useCallback, useEffect, useState } from "react";
import {
  fetchPrivacy,
  fetchSystemStatus,
  listDocuments,
  sendChat,
  uploadDocument,
} from "./api";
import { Council } from "./components/Council";
import { DecisionLantern } from "./components/DecisionLantern";
import { MemoryCards } from "./components/MemoryCards";
import { MistCore } from "./components/MistCore";
import { PrivacyBubble } from "./components/PrivacyBubble";
import { RiskLighthouse } from "./components/RiskLighthouse";
import { SkillCompass } from "./components/SkillCompass";
import { WandererScene } from "./components/WandererScene";
import { useAssistantState } from "./hooks/useAssistantState";
import { useVoice } from "./hooks/useVoice";
import type {
  Character,
  ChatResponse,
  PrivacyInfo,
  SystemStatus,
} from "./types";
import { CHARACTER_LABELS, SKILLS, STATE_LABELS } from "./types";
import "./styles/global.css";

export default function App() {
  const [input, setInput] = useState("");
  const [reply, setReply] = useState("");
  const [character, setCharacter] = useState<Character>("assistant");
  const [lastResponse, setLastResponse] = useState<ChatResponse | null>(null);
  const [status, setStatus] = useState<SystemStatus | null>(null);
  const [privacy, setPrivacy] = useState<PrivacyInfo | null>(null);
  const [docCount, setDocCount] = useState(0);
  const [demoMode, setDemoMode] = useState(false);
  const [busy, setBusy] = useState(false);

  const { state, message, setAssistantState, animateSequence } = useAssistantState();

  const handleVoiceResult = useCallback(
    (text: string) => {
      setInput(text);
      void processMessage(text);
    },
    // eslint-disable-next-line react-hooks/exhaustive-deps
    []
  );

  const { listening, supported, startListening, speak } = useVoice(handleVoiceResult);

  useEffect(() => {
    void fetchSystemStatus().then(setStatus).catch(() => {});
    void fetchPrivacy().then(setPrivacy).catch(() => {});
    void listDocuments().then((d) => setDocCount(d.length)).catch(() => {});
  }, []);

  useEffect(() => {
    if (listening) setAssistantState("listening");
  }, [listening, setAssistantState]);

  const processMessage = async (text: string) => {
    if (!text.trim() || busy) return;
    setBusy(true);
    setReply("");

    await animateSequence([
      { state: "heard", delay: 500, message: "I heard you." },
      { state: "understanding", delay: 600 },
      { state: "searching", delay: 700, message: "Searching your knowledge..." },
      { state: "thinking", delay: 800 },
      { state: "speaking", delay: 400, message: "Answering..." },
    ]);

    try {
      const response = await sendChat(text, { demo: demoMode });

      if (response.state === "warning") {
        setAssistantState("warning", STATE_LABELS.warning);
      } else {
        setAssistantState("completed", STATE_LABELS.completed);
      }

      setCharacter(response.character);
      setReply(response.reply);
      setLastResponse(response);
      speak(response.reply.split("\n")[0]);
    } catch {
      setReply("Connection to the backend failed. Start the API on port 8000.");
      setAssistantState("warning");
    } finally {
      setBusy(false);
      setTimeout(() => setAssistantState("idle"), 4000);
    }
  };

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    void processMessage(input);
  };

  const handleUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
    setAssistantState("executing", "Ingesting document into Fog Memory...");
    try {
      await uploadDocument(file);
      const docs = await listDocuments();
      setDocCount(docs.length);
      setAssistantState("completed", "Document added to the mist.");
    } catch (err) {
      setReply(err instanceof Error ? err.message : "Upload failed");
      setAssistantState("warning");
    }
    setTimeout(() => setAssistantState("idle"), 3000);
  };

  const wakeWord = () => {
    setAssistantState("listening", "Hey Darios...");
    startListening();
  };

  return (
    <div className="app">
      <aside className="sidebar">
        <header className="brand">
          <h1>DARIOS AI</h1>
          <p>The Wanderer Above the Sea of Data</p>
        </header>

        <PrivacyBubble privacy={privacy} />

        <section className="panel-section">
          <h3>Skills</h3>
          <ul className="skill-list">
            {SKILLS.map((s) => (
              <li key={s} className={character === s ? "active" : ""}>
                {CHARACTER_LABELS[s]}
              </li>
            ))}
          </ul>
        </section>

        <section className="panel-section">
          <h3>Memory</h3>
          <ul>
            <li>Documents ({docCount})</li>
            <li>Projects</li>
            <li>Notes</li>
            <li>Templates</li>
          </ul>
          <label className="upload-btn">
            Upload document
            <input type="file" accept=".txt,.md,.json,.csv,.py,.js,.ts,.yaml,.yml,.html,.css" hidden onChange={handleUpload} />
          </label>
        </section>

        <section className="panel-section">
          <h3>Actions</h3>
          <div className="action-grid">
            {["Generate", "Analyze", "Search", "Explain", "Execute"].map((a) => (
              <button key={a} type="button" className="action-chip" disabled={busy}>
                {a}
              </button>
            ))}
          </div>
        </section>

        <section className="panel-section status-panel">
          <h3>System</h3>
          <div className="status-grid">
            <span>Ollama {status?.ollama ? "✓" : "—"}</span>
            <span>Chroma {status?.chroma ? "✓" : "—"}</span>
            <span>Model: {status?.model ?? "—"}</span>
          </div>
          <label className="demo-toggle">
            <input type="checkbox" checked={demoMode} onChange={(e) => setDemoMode(e.target.checked)} />
            Demo mode
          </label>
        </section>
      </aside>

      <main className="main-stage">
        <WandererScene state={state} />
        <MemoryCards cards={lastResponse?.memory_cards ?? []} visible={state === "searching" || !!lastResponse?.memory_cards.length} />
        <SkillCompass active={character} />
        <MistCore state={state} message={message} />

        <form className="chat-bar" onSubmit={handleSubmit}>
          <button type="button" className="voice-btn" onClick={wakeWord} disabled={!supported || busy} title="Hey Darios">
            🎤
          </button>
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder='Ask by voice or type: "Create a Jira user story from this idea..."'
            disabled={busy}
          />
          <button type="submit" disabled={busy || !input.trim()}>
            Send
          </button>
        </form>

        <div className="response-panel">
          <RiskLighthouse
            risk={lastResponse?.risk_assessment}
            onCancel={() => setLastResponse(null)}
            onConfirm={() => void processMessage("Analyze this command safely: " + input)}
          />
          <DecisionLantern lantern={lastResponse?.decision_lantern} />
          <Council council={lastResponse?.council} />
          {reply && <pre className="reply-text">{reply}</pre>}
        </div>
      </main>
    </div>
  );
}
