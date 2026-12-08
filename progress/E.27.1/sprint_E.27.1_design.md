# GitOps training manual format

The Product Owner selected one lesson with a CLI / VS Code switch. The
[Foundation transfer lesson](foundation-transfer-lesson.md) is the authoring
source. This format decision covers the manual. The [E.27 design](../E.27/sprint_E.27_design.md)
and [E.27.1 execution contract](sprint_E.27.1_setup.md) define the exercise and its evidence boundaries.

## Write each step around the developer's decision

Name the operation and identify the starting state, sender and receiver.
Keep the purpose, selected changes, order, expected result and evidence in
shared Markdown. For example, both learners must explain why 1.x receives
define-limit, use-limit and install-limit in that order while diagnostics stays
on 2.x. Both inspect the same source-to-receiver mapping.

Put terminal instructions in a Pandoc fenced div marked `{.cli}`. Put editor
actions, exact field values and screenshots in a sibling div marked
`{.vscode}`. End each unit of work with one shared **Checkpoint** describing
observable Git, application or database state. State which evidence was
recorded in an earlier run and what the learner can verify now. Keep recovery
next to the operation. Describe tool prerequisites and differences in setup
where the developer encounters them.

## Make the hands-on path usable

Keep the mode selector reachable while scrolling. Switching preserves the
current step. Direct links accept `?mode=cli` or `?mode=vscode` followed by
a heading fragment. Both views use the same heading anchors. Print the selected
instructions with the shared checkpoints. Use retained, isolated-window images
next to the VS Code actions they illustrate, with captions and enlargement.

Group runnable Bash commands by working directory and purpose. Put prompts
and expected output in prose outside the copyable block. Mark SQL intended
for an editor as a fenced block with classes `.sql .editor-input`. Mark a
literal field value with a Markdown span carrying `.field-input`. Offer Copy
for each input, preserve whitespace and quoting, and let the learner perform
the paste and execution. Keep reference SQL selectable without an action
that implies it should be run during the Git exercise.

## Build and verify

Run `python3 progress/E.27.1/build_user_manual.py` from the project root with
Pandoc on PATH. The E.27 build entry calls the same builder. It renders once,
embeds screenshots and controls, writes identical HTML at the two existing
sprint paths, and derives the single-mode Markdown companions. Edit the
shared lesson when changing the walkthrough. Relative links must resolve
from either sprint directory.

Compare the two HTML files byte for byte. Open both paths, confirm their
default modes, switch at a checkpoint and follow a direct step link. Check
that the headings, checkpoint text, reference SQL and evidence destinations
agree. Compare copied commands and field values with the authored input,
including multiline SQL and shell quoting. Open the screenshot viewer and
inspect the selected mode in print. Keep these document checks distinct
from claims about executing Git transfers or validating Oracle.

## Apply the format to subsequent training

For E.28, use the receiving pull request and its passing fixture checks as
the shared checkpoint. For E.29, use the visible APEX change and preserved
greeting history across the migration windows. For E.30, trace the same
change from development through its receiving pull request to a validated
release tag. Each exercise can add its own steps and evidence within this
format. [Training backlog](../../BACKLOG.md#pbi-129-replay-the-foundation-migration-across-partner-repositories)

Follow the [sprint manual publication guide](sprint_E.27.1_manual_publication.md)
to stage a lesson, deploy it through GitHub Pages and verify its public training links.
