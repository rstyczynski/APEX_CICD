# Published E.29 2.1.0 VS Code replay

The replay used the published VS Code page and a fresh clone of the walkthrough tag. The lab ran on the dedicated BUG-105 validation VM with app 829003 and the E29_QUALIFIED schema confirmed absent before setup. The required tools passed the numbered preflight. Java and SQLcl came from the previously installed pinned prerequisites.

## Git and GitHub

Ran the terminal portions in integrated Bash in a temporary VS Code profile. The native commands created a receiver branch from the baseline tag, applied and attributed the partner change, and matched the receiving reference tree. The published PR commands created [practice PR #8](https://github.com/rstyczynski/APEX_CICD_E.29/pull/8), ran the web-opening command, and merged the two APEX file changes into `main-e29-rWThUN`. The exact diff was verified through GitHub CLI. The receiver’s shared main ref matched before and after the replay.

Repeated the graphical route in a separate clean receiver clone. Used **Git: Clone**, **Git: Add Remote**, **Git: Fetch From All Remotes**, and the Source Control Graph to create the branch at the tagged baseline and cherry-pick the partner change. Amended the message through the VS Code editor, accepted the save prompt, and opened the Home page YAML diff. The final message contains the full source commit ID and the source tree matches the receiving reference tag.

## APEX

Verified the source identity, ZIP checksum and file contents for both releases. Native SQLcl PROJECT applied baseline 1.1.4 and update 1.2.1 to app 829003. Fresh Chrome sessions signed in as LAB_USER after each deployment. The baseline showed **APEX Delivery Laboratory** and **Create greeting**. The update showed **Hello/World - partner update** and **Save partner greeting**.

Reran the corrected baseline flow from a new checkout and empty target. The partner clone selected only the verified baseline tag, and deployment and a fresh sign-in both passed.

The cleanup command removed only the test targets. The original Podman VM and all previously running containers were restarted. Container identities, volumes, Oracle and APEX inventory, and global Podman connections matched the preflight.

The replay reused the existing isolated validation VM and installed toolchain. It began with a clean checkout and a fresh exercise target.
