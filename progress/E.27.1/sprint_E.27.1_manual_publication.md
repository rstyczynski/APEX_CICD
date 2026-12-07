# Publish a sprint training manual on GitHub Pages

Use this procedure to take a sprint lesson from its maintained source to a verified public URL that a trainer can paste into Slack. The Foundation lesson is live at the [repo_interchange page](https://rstyczynski.github.io/APEX_CICD/repo_interchange/). Its first [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/47908832938) published commit `9c7c7eca10dcd269078577fb731cd09f1d7a7d96` on 7 December 2026.

The corrected walkthrough and ten refreshed VS Code screenshots went live on 7 December 2026 at commit `15ea1de08f8086831e3c9588a83f1c6d7f742b8a`. Both public links opened in their requested mode and showed the revised clone and fetch definitions. All ten screenshots loaded in VS Code mode, and the recovery screenshot opened in the full-size viewer. [CLI](https://rstyczynski.github.io/APEX_CICD/repo_interchange/?mode=cli) · [VS Code](https://rstyczynski.github.io/APEX_CICD/repo_interchange/?mode=vscode) · [Pages deployment](https://github.com/rstyczynski/APEX_CICD/actions/runs/47916486599)

## 1. Prepare the sprint product

Write the walkthrough alongside its sprint evidence. Start with the problem a developer will solve, then take them from a known starting state through the actions to an observable result. Use one shared source for the story, headings, checkpoints, recovery and evidence. Put CLI and VS Code actions inside the matching mode sections. Collect the approved screenshots and their captions. The [format design](sprint_E.27.1_design.md) gives the Markdown conventions, and the [Foundation source](foundation-transfer-lesson.md) is a worked example.

The published Foundation page was reproduced byte for byte with Pandoc 3.9.0.2. Use that version to reproduce this edition.

Use Bash with Git, authenticated GitHub CLI, Python 3, Pandoc and curl. Start inside the project checkout. Keep the same shell through publication. These settings reproduce the Foundation update. For a new sprint, change the sprint, manual and builder paths to its actual products and give it a stable directory such as `training/e28/index.html`. The project root forwards existing Slack links to `repo_interchange/`, preserving the selected mode and section. Keep this redirect when updating the lesson.

```bash
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
repo=rstyczynski/APEX_CICD
sprint=E.27.1
manual="progress/$sprint/sprint_${sprint}_user_manual.html"
builder="progress/$sprint/build_user_manual.py"
destination=repo_interchange/index.html
```

## 2. Render and rehearse locally

The [Foundation builder](build_user_manual.py) reads the shared Markdown, runs Pandoc once, embeds the CSS, screenshots, mode selector and copy controls, and writes both sprint HTML entry points and their single-mode Markdown companions. The comparison below checks the two HTML products byte for byte. For future sprints, use that sprint's agreed output paths.

```bash
python3 "$builder"
cmp progress/E.27/sprint_E.27_user_manual.html "$manual"
```

Open the HTML in a browser. Switch modes partway through an exercise and confirm that the heading and checkpoint stay in view. Paste a multiline CLI command into an empty text buffer and compare it with the source, including quoting. Do the same for editor SQL and a literal field value. Open an image, follow a contents link and inspect print preview in each mode. Check public suitability of the rendered text, embedded images and linked evidence for the intended audience. Publish the evidence and source changes intended for repository readers through the project's normal Git workflow so their GitHub links resolve.

## 3. Stage the website edition

The live project publishes the root of `gh-pages`. Confirm that source, clone the existing publication branch into a fresh temporary directory and keep the sprint checkout separate. GitHub serves the branch after a push. A new lesson belongs at its own path alongside the earlier lessons.

```bash
gh api "repos/$repo/pages" --jq '{html_url,source,status}'
stage=$(mktemp -d)
git clone --quiet --single-branch --branch gh-pages "https://github.com/$repo.git" "$stage/site"
```

The standalone manual contains its visual assets. Its relative evidence links still assume the sprint checkout layout. The following adapter resolves local file links against the manual's directory and points them at the corresponding GitHub files on main. Contents anchors, embedded images, and existing web links keep their original destinations. Set `evidence_ref` to a published commit SHA to pin a future lesson to a particular revision.

```bash
evidence_ref=main
python3 - "$manual" "$stage/site/$destination" "$repo" "$evidence_ref" <<'PY'
from pathlib import Path
import re
import sys
from urllib.parse import urljoin, urlsplit

source, output = map(Path, sys.argv[1:3])
repo, revision = sys.argv[3:]
base = f'https://github.com/{repo}/blob/{revision}/{source.parent.as_posix()}/'

def resolve_link(match):
    href = match[1]
    if not href or href.startswith(('#', '/', '?')) or urlsplit(href).scheme:
        return match[0]
    return f'href="{urljoin(base, href)}"'

output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(re.sub(r'href="([^"]*)"', resolve_link, source.read_text()))
PY
git -C "$stage/site" add -- "$destination"
git -C "$stage/site" diff --cached --stat
```

Review the staged path and file count. An empty diff means the published branch already contains these bytes. In that case skip the commit, push and run watch, and proceed to live verification.

## 4. Publish and follow the deployment

Commit the reviewed page and push the existing branch normally. If Git rejects the push because another maintainer published first, fetch and rebase your commit onto the latest gh-pages, inspect any overlap, and then push again. Keep the existing branch history and other lessons.

```bash
git -C "$stage/site" commit -m "Publish $sprint training manual"
revision=$(git -C "$stage/site" rev-parse HEAD)
git -C "$stage/site" push origin HEAD:gh-pages
```

GitHub starts its native Pages build and deployment. Find the run for this exact commit, then watch it through completion. If the run has yet to appear after the polling window, inspect the repository's Actions tab and Pages source before retrying.

```bash
run_id=''
for attempt in {1..20}; do
  run_id=$(gh run list -R "$repo" --branch gh-pages --commit "$revision" \
    --workflow pages-build-deployment --limit 1 --json databaseId --jq '.[0].databaseId // empty')
  if [[ -n "$run_id" ]]; then break; fi
  sleep 3
done
test -n "$run_id"
gh run watch "$run_id" -R "$repo" --exit-status
```

For the first publication in a different repository, create a dedicated orphan `gh-pages` branch in an empty checkout containing the staged page and an empty `.nojekyll` file. Push that new branch, then select **Settings → Pages → Deploy from a branch → gh-pages → / (root)** if GitHub has not already selected it. Verify the advertised URL and source with the Pages API before sharing it. [GitHub publishing source instructions](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## 5. Verify the public artifact and share the link

Read the actual site address from GitHub. Download the deployed page and compare it with the staged HTML. If an edge cache still serves the previous version, check the deployed commit in Actions, allow propagation and repeat the comparison.

```bash
base=$(gh api "repos/$repo/pages" --jq .html_url)
url="${base%/}/${destination%index.html}"
curl --fail --silent --show-error --location "$url" --output "$stage/live.html"
cmp "$stage/site/$destination" "$stage/live.html"
printf 'CLI: %s?mode=cli\nVS Code: %s?mode=vscode\n' "$url" "$url"
```

Open both printed links in a signed-out browser. Check the initial mode, switch at a checkpoint, copy an input and follow a repository evidence link. Private partner repository links require the learner's own access. Record the page URL, gh-pages commit and successful deployment run with the sprint documentation. Share the verified mode link in Slack. For Foundation, use [CLI](https://rstyczynski.github.io/APEX_CICD/repo_interchange/?mode=cli) or [VS Code](https://rstyczynski.github.io/APEX_CICD/repo_interchange/?mode=vscode).

To undo a faulty publication, revert its commit on the current publication branch, review the affected path, push the revert and repeat deployment and live verification. The temporary directory printed by `echo "$stage"` contains only the publication clone and downloaded verification copy and can be discarded after verification.
