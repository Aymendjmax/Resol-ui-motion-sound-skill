# Security Policy

Resolui is a local, offline toolkit (no network calls at runtime besides your own `ffmpeg`). Relevant risks: malicious media files processed by `ffmpeg`/`ffprobe`, and unsafe JSON/event sheets from untrusted sources (event sheets are data only — they are never executed).

- **Report a vulnerability** privately: *Security → Report a vulnerability* on the repository (GitHub private advisory).
- Please do not open public issues for security problems. We aim to acknowledge within 7 days.
- **Secrets:** never commit tokens or keys. If you ever pasted a token into a chat, issue or file, revoke it immediately in GitHub settings.
- Keep `ffmpeg` up to date; process only media you trust.
