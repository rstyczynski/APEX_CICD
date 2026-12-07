# E.28 conversation archive method

[Snapshot index](index.md) records each export and exact coverage. [Native reader](../read_history_api.py) invokes Codex app-server stdio `thread/read` with `includeTurns=true`; [renderer](../archive_chat.py) supplements exact tool arguments/results and the actual project-instructions user turn from persisted current-thread records. The sandboxed app-server startup failed; the permitted outside-sandbox retry succeeded.

Paired Markdown and HTML show actual chronological User and Assistant text; tools have separate associated timelines and native structured sources. Internal reasoning, system/developer instructions and duplicate state are excluded. Credential-shaped tokens and personal email addresses are explicitly redacted; unreviewed image media is omitted with a coverage note. Upstream truncation remains identified. No missing turns are reconstructed. Buffered and subsequent messages require another snapshot; no completeness claim is made.

Readable views normalize trailing whitespace; native structured sources preserve recorded message content separately.
