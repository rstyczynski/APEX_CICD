# E.20 design

Status: Accepted under delegated YOLO authority, 2026-12-01. Feasibility qualification precedes target deployment.

## Design

### Sprint E.20

#### PBI-088

The exact feature table sets are declared before feature work: A owns only E20_OWNER.FEATURE_A; B owns only E20_OWNER.FEATURE_B; C owns only E20_OWNER.FEATURE_C. The sets are pairwise disjoint. Baseline tables contain synthetic retained rows. Each developer adds FEATURE_NOTE with a feature-specific default and changes its APEX Home region to render that database value. Three separate APEX applications (820201, 820202, 820203) isolate the UI source as well. Separate applications are a bounded experiment choice; the criterion does not require a shared application. This does not qualify independent edits of the same application export.

Use the already prepared E4A/B/C databases for isolated author schemas and E4I for a new target schema, all named E20_OWNER in their respective PDBs. Existing E1 schemas, applications and retained users remain outside the experiment. New workspace E20 has a fixed identifier and new accounts. Credentials and private SQLcl profiles are generated under an OS temporary directory, never in scratch or versioned files. Existing author databases are opened as needed; scratch stores only disposable checkouts/builds.

Git holds the common native baseline, three feature branches and the selected release branch. SQLcl PROJECT exports actual database/APEX state, stages each branch into its native directory, verifies it, numbers/releases, packages and deploys. Preserve A/C stage directories byte-for-byte in the release; preserve B’s branch/source/stage unchanged. GitHub Actions separately tests each actual feature migration against an Oracle database, with a matching expected table/column/default and UI-source contract. Actual APEX rendering is independently verified in browser on author and release target; a source check alone is not claimed to prove UI behavior.

Native operations and sequencing remain explicit. Small adapters check the qualified tool/build, establish a private connection, capture output and reject native errors. No custom release engine or pipeline controller is introduced. Use the existing qualified SQLcl 25.4.1.022.0618 executable, project version 25.4.1.0, checksum b717d83aa1a7ada2ca38e7c8be5b369ea6a2f9f50c5fdb55e18d263b471ecab9. [Oracle PROJECT reference](https://docs.oracle.com/en/database/oracle/sql-developer-command-line/25.4/sqcug/project.html) defines native operations; [architecture](../../docs/architecture.md#native-technology-responsibilities) owns responsibility boundaries.

## Sprint children

PBI-088.1, parent PBI-088: establish common baseline and three isolated, independently staged UI/database contributions with declared table sets. Acceptance is actual source/stage identities, nonempty native migrations, author UI observations and three passing pipeline runs. No child dependency.

PBI-088.2, parent PBI-088: assemble A/C in one numbered native release while preserving B, deploy, verify UI/database/data retention and repeat. Depends on PBI-088.1. Acceptance includes native include graph, artifact, before/after/repeat observations and browser captures.

PBI-088.3, parent PBI-088: execute full gates and deliver reproducible walkthrough, presentation, offline gallery, chat archive, documentation audit and closure. Depends on PBI-088.2. Acceptance is six gate logs, rendered/readable artifacts, verified local links and recorded closure. Children refine the parent and add no product scope.

### Testing Strategy

Test: smoke, unit, integration. Regression: smoke, unit, integration; no component filter. New smoke checks workflow/source/toolchain contracts. New unit checks declaration disjointness and acceptance-reader refusal of missing, excluded or changed staged evidence using synthetic inputs. New integration requires successful real GitHub feature runs and actual native target/browser/repeat receipts. Synthetic contracts do not establish Oracle behavior.

## Test Specification

SM-20: Native project source and workflow sanity; fail on missing feature declarations, wrong tool pin or syntax failure. Target: tests/smoke/test_pipeline.sh.

UT-20: Evidence/declaration contracts; valid disjoint case accepted, overlapping tables, missing feature pipeline, B inclusion or missing A/C stages refused. Target: tests/unit/test_pipeline.sh. These are isolated synthetic contracts.

IT-20: Real independent A/B/C pipeline success, native stage paths and release archive, selected target columns and A/C UI values, B baseline/exclusion, equal retained rows and zero new repeat migrations. Target: tests/integration/test_pipeline.sh. Real SQLcl/Oracle/APEX/browser evidence required.

All tests trace to PBI-088; SM-20 supports R1/R2/R3/R11, UT-20 supports fail-closed evidence handling, IT-20 establishes R1–R6 with linked underlying execution records. [Checklist](sprint_E.20_checklist.md) owns requirement coverage; [setup](sprint_E.20_setup.md) owns activation and authority.

## Qualified checkout correction and release include assembly

Native SQLcl 25.4.1 failed to emit table alterations from linked Git worktrees and native verify rejected the incomplete stage. Identical committed source in an ordinary independent clone produced the missing native ALTER TABLE and passed verify. All accepted staging therefore uses standalone clones; no version/configuration bypass or custom migration generator is used. Failed worktree receipts remain evidence.

The two selected branches change distinct application files and native stage directories. Their shared release include list is append-only. Use Git’s built-in union merge attribute for that generated XML list, then require native verify to accept the combined include graph with no duplicate or missing changes. This is a bounded integration choice, not a feature-conflict detection/resolution experiment. No custom Git merge driver or application conflict policy is introduced.

## Combined verification scope refinement

The accepted source/stage proof is each feature’s full native verify against main plus SHA-256 identity of those original stage files and selected application exports in the assembled source/archive. The combined native verify compares the already assembled source ref to the release branch to validate the native graph and snapshots without requesting regeneration into a release-ac stage. A diagnostic full comparison to main and diagnostic restage expose behavior associated with that comparison context and remain failed/rejected evidence; branch scoping is an inference, not an established SQLcl root cause. The two original native migration directories alone must execute. This refines verification mechanics, adds no substitute lifecycle engine and does not relax any PBI-088 acceptance criterion.

## Disposable UI authoring boundary

The authored APEX component import recipe is disposable fixture-authoring code, using the generated import API pattern to define the Home page before native capture. It is not a new supported production authoring API and does not qualify SRS FR-13 automation of App Builder. All accepted delivery operations consume native SQLcl-generated exports and use native PROJECT lifecycle commands. Human/Builder authoring remains the product path; this bounded experiment does not claim general automated APEX authoring or full production FR-13 compliance. No APEX repository tables are written directly.
