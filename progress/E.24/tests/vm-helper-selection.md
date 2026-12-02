# VM helper selection

Native Podman debug selects /opt/homebrew/bin/krunkit 1.1.1, then passes --nested. The prepared cached helper reports 1.3.2. Its SHA256 is 2603510af389472431dabed892267c92c9b9fa0a11d9fddbee1038013f7d93dc. Select this executable explicitly for this recovery using ephemeral /private/tmp/e24-podman-start.conf. This file is generated from observed executable paths, not loaded from a scratch environment/configuration authority. No persistent environment or credential source is created.
