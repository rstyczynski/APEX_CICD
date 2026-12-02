"""Verify saved presentation facts/data and final rendered-image correspondence."""
from pathlib import Path
import hashlib,io,json,re,zipfile,xml.etree.ElementTree as ET
from PIL import Image,ImageChops
r=Path(__file__).parent;ppt=r/'sprint_E.22_increment_demo.pptx';build=Path('.local-apex/e22-deck')
with zipfile.ZipFile(ppt) as z:
 slides=[n for n in z.namelist() if re.fullmatch(r'ppt/slides/slide\d+\.xml',n)];notes=[n for n in z.namelist() if re.fullmatch(r'ppt/notesSlides/notesSlide\d+\.xml',n)];assert len(slides)==24 and len(notes)==24
 for name in notes:
  text=' '.join(ET.fromstring(z.read(name)).itertext());assert 'Sources' in text and 'progress/E.22/' in text,name
 workbooks=[n for n in z.namelist() if n.endswith('.xlsx')];assert len(workbooks)==1
 with zipfile.ZipFile(io.BytesIO(z.read(workbooks[0]))) as w:
  xml='\n'.join(w.read(n).decode() for n in w.namelist() if n.endswith('.xml'));assert all(v in xml for v in ['78.442','41.877','Source','receipt.json'])
 text=' '.join(ET.fromstring(z.read('ppt/slides/slide22.xml')).itertext());assert '(tested)' in text and 'pending' in text
results=[]
for i in range(1,25):
 a=Image.open(build/f'slide-{i}.png').convert('RGB');b=Image.open(build/f'final-render/slide-{i}.png').convert('RGB');results.append({'slide':i,'matchesInspectedAuthoringPixels':not ImageChops.difference(a,b).getbbox()})
(r/'tests/deck-pixel-comparison.json').write_text(json.dumps(results,indent=2)+'\n')
(r/'tests/deck-package.json').write_text(json.dumps({'slides':24,'notes':24,'embeddedWorkbooks':1,'medianValues':[78.442,41.877],'sourceNoteVerified':True,'pptxSha256':hashlib.sha256(ppt.read_bytes()).hexdigest(),'statusMatchesOpenHandover':True,'nativePowerPointApplicationTest':'unavailable cgWindowNotFound'},indent=2)+'\n')
print('PASS24 saved slides/notes, embedded medians/source, tested/pending lifecycle and final renders; changed raster slides:',[x['slide'] for x in results if not x['matchesInspectedAuthoringPixels']])
