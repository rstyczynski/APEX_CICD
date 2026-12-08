# E.29 conversation archive method

[Snapshot index](index.md) records each timestamp/thread export and its exact message range. The [native reader](../read_history_api.py) uses Codex app-server stdio thread/read with includeTurns=true. Sandboxed startup exited 1; the permitted outside-sandbox retry succeeded. The [renderer](../archive_chat.py) also reads actual persisted current-thread records for chronological conversation text, original tool arguments/results and the initial project-instructions turn.

Paired Markdown and HTML separate labeled actual User/Assistant text from associated tool timelines. Structured source is retained separately. Internal reasoning, system/developer instructions and duplicate state/accounting are excluded. Credential-shaped tokens/personal email addresses are explicitly redacted; unreviewed image media is omitted with a note. Truncated tool returns, unavailable history, buffered and subsequent messages remain limitations. No missing content is reconstructed and no complete-export claim is made. Later snapshots capture additional accessible turns.

## Later-corrected observations

Conversation and tool views preserve actual historical statements, including the later-withdrawn zero-window inference. They are not a validation of every historical claim. The [window-inventory correction](../tests/window-inventory-correction.md) distinguishes missing optional data from observed zero counts; raw accessible messages/results remain unchanged and later correction messages retain their actual chronological position.
