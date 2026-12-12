# Existing adjacent backlog proposals — E.31 scope context

Captured verbatim from the Product Owner’s local BACKLOG.md on 2026-12-12T12:21:49.441432+00:00. Source file SHA-256: c690795bdf75eeb968bdbc1c45b3c13510e1fda86b27bd593240f5b68c661d1e. These were already registered proposals, not new E.31 items or assignments. The editable root backlog remains authoritative; this snapshot preserves context that is not included in the scoped E.31 publication of PBI-136.

### PBI-137. Install the CLI tools required by Foundation lessons E.27–E.30

Provide a repeatable installation of the approved command-line tools and builds required by lessons E.27 through E.30, including Bash, Git, GitHub CLI, Python, Java, and SQLcl where required, plus the Podman CLI for the local lab route. Learners can also supply their own compatible tools using the existing environment configuration. Learners who change their tools manage the change themselves and update the local lab configuration file in their home directory manually.

Test: Verify that each applicable lesson’s CLI tool checks pass in Bash using both the standard installation and compatible learner-provided tools selected through the home-directory lab configuration.

Status: Proposed

### PBI-138. Verify Foundation lab readiness before running a lesson

Use the existing read-only checks to verify the selected lesson’s CLI tool versions and the GitHub access required for its operations. For database lessons, also verify the intended Oracle PDB and APEX/ORDS endpoints. If a check fails, identify what the learner needs to fix before any push, app reset, or deployment.

Test: Show that a valid configuration passes and that a wrong SQLcl build, insufficient repository permissions, or a wrong database target each produces a specific error before any push, app reset, or deployment.

Status: Proposed

### PBI-139. Configure Foundation labs to use a learner-provided Oracle stack

Expose the existing E.29 and E.30 option to use a learner-provided Oracle Database, APEX, and ORDS stack. Present it alongside local stack installation, before lab schema and app configuration. Let learners supply the Oracle PDB connection string, the ORDS URL, and the required passwords through the private credential entry supported by the lesson.

Test: Follow the published E.29 and E.30 setup from a fresh learner session against a compatible, separately hosted training PDB, verify the supplied connection and credentials, and configure the lab schema and deploy the baseline to the intended app without exposing passwords.

Status: Proposed
