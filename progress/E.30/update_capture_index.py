"""Append the explicitly reviewed E.30 interaction ledger and rebuild the offline gallery."""
from pathlib import Path
import json,shutil,subprocess
from PIL import Image
r=Path(__file__).parent/'screenshots';raw=r/'raw';raw.mkdir(exist_ok=True)
entries=[
('application-updated-save-partner-greeting.png','Transferred Save partner greeting control','Native patch deployment changes the actual control and page title; this capture precedes the browser save.','R5/R7','../tests/native-patch-candidate-deploy.log'),
('application-release-inputs-before-save.png','Release inputs selected before the save','Hello E30 and World release are selected without changing configured defaults.','R5/R7','../tests/patch-choices.log'),
('application-release-greeting-saved.png','One actual greeting save succeeds','The actual application reports Hello E30 World release saved to history after one click.','R5/R7','../tests/patch-browser-readback.log'),
('application-release-history-refreshed.png','Original report refresh shows exact persisted result','The report shows exactly one new ID21 alongside original ID1. Independent SQL checks full data/configuration equality.','R5/R7','../tests/patch-browser-readback.log'),
('migration-installed-components.png','Fresh migrated components, initial report framing','Actual E30_MIGRATION report shows Foundation, Hello and World2.0.0. A later enlarged view improves presentation readability.','R7','../tests/migration-final-preservation.log'),
('migration-preserved-hello-config.png','Migrated Hello configuration remains','Actual report preserves the blank prefix and Hello default; full configuration equality is checked in SQL.','R7','../tests/migration-final-preservation.log'),
('migration-preserved-world-config.png','Migrated World configuration remains','Actual report preserves the blank prefix and World default; full configuration equality is checked in SQL.','R7','../tests/migration-final-preservation.log'),
('migration-history-report.png','Fresh migrated history report','The actual migrated target exposes retained and newly written history; the later ascending view exposes original IDs.','R7','../tests/migration-final-preservation.log'),
('vscode-released-history-returned-to-develop.png','Released patch returns before native minor development','A fresh fetch shows v1.0.1 and the actual released-history return preceding native feature/integration commits.','R6/R8','../tests/hosted-evidence.json'),
('vscode-fetch-partner-source.png','Fetch partner refs without importing tags','The isolated VS Code terminal adds/fetches the actual companion remote using --no-tags.','R1/R8','../tests/hosted-evidence.json'),
('vscode-history-range-first-view.png','First history inspection uses a moving range','This initial inspection used develop first-parent history. A fixed actual receiving-base range replaces it in the next selection capture.','R8','../sprint_E.30_implementation.md'),
('vscode-original-pr-and-passing-check.png','Inspect the actual original PR and repaired check','GitHub CLI in the isolated integrated terminal shows the source/base and corrected passing check.','R3/R8','../tests/hosted-evidence.json'),
('vscode-selected-sql-and-exclusion.png','Inspect the fixed receiving range and SQL inventory','The actual receiving-base range shows ordered source attribution; partner_diagnostic.sql is absent from the receiving inventory.','R1/R8','../tests/hosted-evidence.json'),
('migration-original-history.png','Ascending original history after fresh migration','At150% browser zoom, actual original IDs1–4 include Legacy E29 arbitrary text. This read-only repeat does not replay a write.','R7','../tests/migration-final-preservation.log'),
('migration-installed-components-readable.png','Enlarged migrated component versions','At150% zoom, all three actual2.0.0 version rows remain readable for gallery and slides.','R7','../tests/migration-repeat-preservation.log'),
('application-final-readable-control.png','Enlarged current native candidate control','Later read-only inspection after native1.3.0 deployment shows the retained Save partner greeting control.','R5/R10','../tests/minor-readback.log'),
('application-final-readable-history.png','Enlarged current two-row persisted history','Later read-only inspection at150% confirms ID21 Hello E30 World release and original ID1 remain visible. Exact SQL preservation passes.','R5/R10','../tests/minor-readback.log')]
items=json.loads((r/'captures.json').read_text());known={x['file'] for x in items}
for f,c,o,q,e in entries:
 if f in known:continue
 p=r/f
 if f.startswith('vscode-'):
  shutil.copy2(p,raw/f);im=Image.open(p);im.crop((0,0,im.width,min(im.height,1000))).save(p)
 framing='Application viewport cropped from direct target-window capture; session-bearing browser chrome is excluded.' if not f.startswith('vscode-') else 'Reframed direct isolated VS Code window; original is retained under raw/'+f+'.'
 items.append({'file':f,'caption':c,'observed':o,'requirement':q,'record':e,'framing':framing})
(r/'captures.json').write_text(json.dumps(items,indent=2)+'\n')
subprocess.run(['python3',str(Path(__file__).parent/'build_gallery.py')],check=True)
