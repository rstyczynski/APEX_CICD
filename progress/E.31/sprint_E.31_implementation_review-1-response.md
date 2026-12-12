# E.31 construction review response

Round: E.31 Phase 3, 1, engineering response. Revision: ec5356ae909bbbd2c6c95e6c6856e53ab4a4fe4b plus working corrections; no completion commit yet. Reviewer: manager. Scope: R1-H1–H4 and R1-M1–M5. Inputs: [review](sprint_E.31_implementation_review-1.md), revised code/design/tests.

All findings agreed as source-backed construction defects or coverage gaps. None was reproduced as damage to an existing workload. Corrections remain subject to independent recheck.

R1-H1: the actual wrapper checks APEX_TRAINING_TARGET before tool or lifecycle dispatch. Fast tests execute the real shell wrapper with an intercepted checker: --check selects the external checker, conflicting --install makes no delegated call.

R1-H2: selected a smaller compatibility correction than restoring shared-resource rebuild. The historical --rebuild path is retired with a read-only refusal and migration guidance, before any private-record access or mutation. PBI-136 requires replacement and explicit preservation, not this historical reconstruction interface. The design records this YOLO decision. New initialization remains the supported route; the protected E.1 record is neither read nor overwritten. The fast test proves the retired route calls no delegated executable. Historical prior-sprint records are left unchanged and are not current instructions.

R1-H3: complete mount topology now refuses any additional bind/tmpfs mount, and only known inherited container image metadata is allowed. Non-container legacy objects must carry no unexplained metadata. Fast tests independently exercise the foreign-owner and bind cases with zero native mutations plus a positive genuine legacy topology.

R1-H4: a canonical home lock derives from native engine hostname/storage identity plus lab, independently of selected cache path. A separate cache lock protects atomic updates. A two-process test uses distinct cache paths and proves the second cannot cross the resource-inventory/mutation boundary until release.

R1-M1: prerequisites now require Python 3.11+. Default apex-cicd bootstrap starts or creates the named native machine when unavailable, with fast missing/stopped-machine dispatch tests. Custom connections require their configured engine. Foundation --check requires workspace state and selected private authentication, and verification emits APEX_TRAINING_LAB_READY for a prepared workspace.

R1-M2: the canonical private lifecycle state records the fully validated removal set's native container/network/secret IDs and volume creation identities before first removal. Retry revalidates remaining identities and refuses replacements/newly selected resources before mutation. The receipt is ownership recovery evidence, never functional acceptance authority. Fast tests inject an interruption after the first actual fake-executor removal, then resume the remaining set and reject a foreign replacement.

R1-M3: live qualification now attaches a real unrelated workload to the first stack's network and requires zero-removal refusal, read-only inventory and disjoint preservation success. Standalone --all will run with gamma and delta both carrying SQL sentinels. Negative verification checks require the expected version/password diagnostics. Private rotation explicitly redacts the new value as well as cached values. Native integration remains pending.

R1-M4: removal eligibility/consumer checks run only for actual selected deletions. Inventory/preservation do not apply deletion-only consumer guards. Fast assertions and the current native development preservation scenario cover this distinction.

R1-M5: complete cache account/version/port/workspace/active fields are validated before lifecycle mutation. Successful cleanup marks matching records inactive while retaining private defaults/history; dry-run and failed removal do not falsely mark completion. Cache schema, bookkeeping and receipt behavior have focused assertions.

Checks performed: Python compilation, Bash parsing and focused unit selector (three groups passing). Development first-stack installation passed real native versions, HTTP, workspace and private credentials; second-stack preservation is in progress. Formal quality gates, published HTML, gallery and slide inspection remain pending.
