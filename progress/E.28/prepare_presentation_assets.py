"""Crop reviewed app captures for readable slides, retaining all original evidence."""
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[2];work=root/'.local-apex/E.28/presentation';work.mkdir(parents=True,exist_ok=True)
for source,name,box in [('02-forward-pr-exact-diff.png','diff.png',(690,980,2490,1410)),('03-forward-native-check-passed.png','check.png',(60,990,2490,1370)),('04-private-protection-unenforced.png','gate.png',(650,610,2490,900)),('17-native-failed-check-merge-disabled.png','failure.png',(60,900,1780,1180)),('25-vscode-reverse-three-picks.png','reverse.png',(705,280,2395,810))]:
 Image.open(root/'progress/E.28/screenshots'/source).crop(box).save(work/name)
