# E.29 conversation archive method

[Snapshot index](index.md) records each timestamp/thread export and its exact message range. The [native reader](../read_history_api.py) uses Codex app-server stdio thread/read with includeTurns=true. Sandboxed startup exited 1; the permitted outside-sandbox retry succeeded. The [renderer](../archive_chat.py) also reads actual persisted current-thread records for chronological conversation text, original tool arguments/results and the initial project-instructions turn.

Paired Markdown and HTML separate labeled actual User/Assistant text from associated tool timelines. Structured source is retained separately. Internal reasoning, system/developer instructions and duplicate state/accounting are excluded. Credential-shaped tokens/personal email addresses are explicitly redacted; unreviewed image media is omitted with a note. Truncated tool returns, unavailable history, buffered and subsequent messages remain limitations. No missing content is reconstructed and no complete-export claim is made. Later snapshots capture additional accessible turns.

## Later-corrected observations

Conversation and tool views preserve actual historical statements, including the later-withdrawn zero-window inference. They are not a validation of every historical claim. The [window-inventory correction](../tests/window-inventory-correction.md) distinguishes missing optional data from observed zero counts; raw accessible messages/results remain unchanged and later correction messages retain their actual chronological position.

## Eleventh continuation final-refresh limitation

The immediate snapshot `20261208T063711785672Z_01a252ae-5cc7-71b1-922a-af3427f0b73f` was exported successfully, including the preceding final response and current retry request. A later final refresh through the same supported history reader did not execute: the tool returned `CreateProcess ... Rejected("rejected by user")`. The denied command was not rerun or bypassed. The immediate snapshot covers messages1–110 and908 tool records through its disclosed cutoff; later eleventh-continuation browser failures, audit edits, this denial and following messages are not claimed captured by that snapshot. No substitute transcript is reconstructed. Preserve these later turns on a future authorized continuation.

## Coverage resumed on the twelfth continuation

The Product Owner explicitly renewed the history archive request after interrupting the prior turn and reporting Chrome available. The supported immediate export succeeded as `20261208T063816491442Z_01a252ae-5cc7-71b1-922a-af3427f0b73f`. Its separate tool activity retains the earlier `rejected by user` denial and preceding access/audit records; its conversation includes the actual interruption/retry instructions. This later authorized snapshot covers the preceding final-refresh gap within its own disclosed cutoff (messages1–115,920 tool records). The earlier denial was not retried during the denied turn or rewritten as success. Buffered/later turns and upstream truncations remain excluded as stated per snapshot.

## Coverage resumed after the thirteenth final-refresh denial

The thirteenth final reader invocation was denied with `rejected by user` before execution, and the turn was then interrupted. The Product Owner's new explicit archive request authorized the successful immediate fourteenth snapshot `20261208T064112264781Z_01a252ae-5cc7-71b1-922a-af3427f0b73f`. This later snapshot preserves that actual denial and the interruption/retry instructions within its stated cutoff. The denied invocation is never labeled an export, and no missing event is reconstructed.

## Fifteenth continuation final-refresh denial

The fifteenth-continuation final history-reader command was denied before execution with “rejected by user” and was not rerun or bypassed. The successful immediate snapshot 20261208T064253924744Z_01a252ae-5cc7-71b1-922a-af3427f0b73f remains the latest export (messages1–132,970 tool records, with its disclosed cutoff). Later Chrome failure/audit edits, this denial and following turns are outside that snapshot; no transcript is reconstructed. Preserve them on a future explicitly authorized continuation.

## Sixteenth-continuation native access and coverage

The renewed user instruction authorizes the immediate064413704964Z snapshot and later072413740838Z supported native reader refresh. These retain accessible preceding attempts, interruptions and denied actions within their own cutoffs; the earlier denied invocation remains a denial. The072413740838Z snapshot covers actual164 conversation messages and1395 tool records through07:23:23.620Z with63 reviewed local tool images. Writer buffering, later messages, upstream truncation and omitted unreviewed/private/inaccessible media remain explicit. Both readable indexes and separate associated tool files are regenerated from actual native source, with no reconstructed turn.

New native home-folder picker metadata and an unrelated transient device notification are explicitly redacted. Raw login/session-window previews and the uncropped notification image are not allowlisted. Only inspected synthetic training viewport crops and reviewed presentation images are retained. Removing agent-created local copies does not erase prior tool/chat/service output. No full-conversation or full-media completeness claim is made.

## Inherited private-label correction

Final privacy verification found that this continuation's sentinel-only redaction input omitted three explicit private labels known to preceding native exporter calls. Eighteen text/structured files in064413704964Z,072413740838Z and073035334412Z are corrected with explicit redaction markers. The exporter now carries forward prior explicit labels from the same accessible native thread. [Correction receipt](../tests/archive-inherited-redaction-correction.json) records affected filenames without repeating private labels. No conversation is reconstructed and no earlier redaction is removed. The first corrected064413704964Z snapshot had already reached published evidence commit1eb5b97d; a corrective commit removes the metadata from the branch tip, but earlier Git objects and tool/service output may retain it. No destructive history rewrite is performed or falsely claimed.

### Redaction-input audit correction

The initial carry-forward diagnostic searched raw native records and also matched examples/patterns inside recorded source code and duplicated state. Its three additional candidates are not established private identifiers. A broad substring scan then matched ordinary source/embedded-image text and failed; it is not evidence that private credentials or document names were exposed. The exporter now derives carry-forward labels only from actual standalone exporter invocations in native custom-tool-call command arguments, excluding internal/duplicated state and source-code examples. The18 explicit extra redactions already made affect separate tool/code records; the actual readable User/Assistant conversation was unchanged. Those three snapshots disclose this additional over-redaction rather than claiming exact unredacted tool coverage. A fresh supported snapshot uses the corrected actual-call selection. Earlier warning language describes a suspected redaction-input issue, not a confirmed new private-data leak. Known raw home-picker/notification/session media remain excluded; deleting local copies or changing current files still cannot erase prior service/Git records.
