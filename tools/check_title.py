"""Regression checks for the OmSTU title-page signature and assessment blocks."""
import argparse
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET

NS = {'p': 'http://www.w3.org/1999/xhtml'}

def check(pdf, kind):
    xml = subprocess.check_output(['pdftotext', '-f', '1', '-l', '1', '-bbox-layout', str(pdf), '-'])
    page = ET.fromstring(xml).find('.//p:page', NS)
    words = [(w.text, *[float(w.attrib[k]) for k in ('xMin', 'yMin', 'xMax', 'yMax')]) for w in page.findall('.//p:word', NS)]
    if kind == 'Thesis':
        signatures = sorted(w[2] for w in words if w[0] == 'подпись')
        dates = sorted(w[2] for w in words if w[0] == 'дата')
        assert len(signatures) >= 3 and len(signatures) == len(dates), 'Incomplete signature block'
        assert all(abs(a-b)<1 for a,b in zip(signatures, dates)), 'Signature and date labels misaligned'
        assert all(b-a >= 39 for a,b in zip(signatures, signatures[1:])), 'Signature groups too close'
    else:
        grade = next(w for w in words if w[0] == 'Оценка:')
        left, right = 85.04, float(page.attrib['width'])-42.52
        split = (right-left)/3
        top = next(w[2] for w in words if w[0] == 'Выполнение')
        centers = []
        for i in range(3):
            cell = [w for w in words if left+i*split < (w[1]+w[3])/2 < left+(i+1)*split and top-2 <= w[2] < grade[2]-20]
            assert cell, 'Empty assessment heading'
            centers.append((min(w[2] for w in cell)+max(w[4] for w in cell))/2)
        assert max(centers)-min(centers)<2, f'Assessment headers not vertically centered: {centers}'
        # Use rendered horizontal rules, rather than the bounding box of the text alone.
        with tempfile.TemporaryDirectory() as temp:
            prefix = Path(temp)/'title'
            subprocess.run(['pdftoppm','-f','1','-l','1','-r','144','-gray','-singlefile',str(pdf),str(prefix)],check=True)
            data = prefix.with_suffix('.pgm').read_bytes()
        magic, dims, maximum, pixels = data.split(b'\n',3)
        assert magic==b'P5' and maximum==b'255', 'Unexpected raster format'
        width,height = map(int,dims.split())
        scale=width/float(page.attrib['width'])
        x0,x1=int((left+2)*scale),int((right-2)*scale)
        y0,y1=max(0,int((grade[2]-50)*scale)),int(grade[2]*scale)
        rules=[y for y in range(y0,y1) if sum(v<225 for v in pixels[y*width+x0:y*width+x1])>0.85*(x1-x0)]
        assert rules, 'Assessment table bottom rule not found'
        gap=grade[2]-max(rules)/scale
        assert gap>=6, f'Grade too close to table: {gap:.2f} pt'
        print(f'Assessment gap: {gap:.2f} pt')
    print(f'{pdf}: title-page layout passed')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('pdf',type=Path)
    p.add_argument('--type',choices=['Thesis','Coursework','Courseproject'],required=True)
    args=p.parse_args()
    check(args.pdf,args.type)
