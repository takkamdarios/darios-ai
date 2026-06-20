# DARIOS AI — Desktop

Windows desktop shell with **The Wanderer Interface** and **Mist Core** visual states.

## Stack options

| Option | Pros |
| --- | --- |
| **Tauri 2** | Smaller binary, Rust backend, native feel |
| **Electron** | Rich ecosystem, faster initial prototyping |

Recommendation: **Tauri 2** for a premium Windows `.exe` experience.

## Planned structure

```
desktop/
├── src/
│   ├── components/
│   │   ├── MistCore/         # Central visual orb
│   │   ├── WandererScene/    # Mountain + fog canvas
│   │   ├── SkillCompass/     # Character routing UI
│   │   └── PrivacyBubble/    # Local mode indicator
│   ├── states/               # Idle, Listening, Thinking, Speaking, Done
│   └── hooks/                # Voice, backend WebSocket
├── package.json
└── src-tauri/                # If using Tauri
```

## Visual states (MVP)

1. **Idle** — calm fog
2. **Listening** — microphone waves
3. **Thinking** — neural constellation
4. **Speaking** — waveform pulse
5. **Done** — clear horizon

See [docs/VISUAL_IDENTITY.md](../docs/VISUAL_IDENTITY.md).

## Development

```powershell
npm install
npm run dev
```

## Build Windows `.exe`

```powershell
npm run build
```

Output: `src-tauri/target/release/` (Tauri) or `dist/` (Electron).
