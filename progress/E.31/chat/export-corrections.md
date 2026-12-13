# Chat readable-view corrections

Standalone generated environment-context envelopes are state metadata, not human User turns. The exporter now excludes them. Actual user instructions, requests, assistant responses and tools remain chronological and unchanged. Structured native JSON/JSONL sources remain preserved. A readable-view correction removes only the generated envelope and updates its counts and navigation; it does not reconstruct missing turns.

- 20261212T230655848191Z_01a26a04-2259-7da2-bcfa-91c74557d670: removed 1 generated context envelope from User sections. [Original pre-correction views](20261212T230655848191Z_01a26a04-2259-7da2-bcfa-91c74557d670-before-context-classification.zip) retain the prior bytes as a historical export supplement; the matching Markdown/HTML conversation views now contain only actual turns.
